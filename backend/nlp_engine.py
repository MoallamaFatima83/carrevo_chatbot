"""
Carrevo NLP engine.
- Text preprocessing with NLTK (tokenize, stopwords, lemmatize)
- Intent classification with scikit-learn (TF-IDF + LinearSVC)
- Skill entity extraction with spaCy PhraseMatcher
- Career-path recommendation with TF-IDF + cosine similarity
"""

import json
import random
import re
import os

import nltk
import numpy as np
import spacy
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.svm import LinearSVC

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# Check preinstalled NLTK data without making network requests during import.
# ---------------------------------------------------------------------------
NLTK_RESOURCES = {
    "punkt": "tokenizers/punkt",
    "punkt_tab": "tokenizers/punkt_tab",
    "stopwords": "corpora/stopwords",
    "wordnet": "corpora/wordnet",
    "omw-1.4": "corpora/omw-1.4",
}
for pkg, resource_path in NLTK_RESOURCES.items():
    try:
        nltk.data.find(resource_path)
    except LookupError as exc:
        if pkg in {"wordnet", "omw-1.4"}:
            try:
                nltk.data.find(f"{resource_path}.zip")
                continue
            except LookupError:
                pass
        raise RuntimeError(
            f"Missing NLTK data '{pkg}'. Install it with: python -m nltk.downloader {pkg}"
        ) from exc

lemmatizer = WordNetLemmatizer()
STOP_WORDS = set(stopwords.words("english"))

# spaCy model (install with: python -m spacy download en_core_web_sm)
try:
    nlp = spacy.load("en_core_web_sm")
except OSError as exc:
    raise RuntimeError(
        "Missing spaCy model 'en_core_web_sm'. Install it with: python -m spacy download en_core_web_sm"
    ) from exc

SKILL_VOCAB = [
    # Tech / engineering
    "python", "java", "javascript", "c++", "c", "html", "css", "sql", "react", "flask",
    "django", "node.js", "excel", "statistics", "machine learning", "scikit-learn",
    "tensorflow", "pytorch", "pandas", "numpy", "data visualization",
    "docker", "kubernetes", "linux", "ci/cd", "cloud", "aws", "azure", "gcp",
    "networking", "cybersecurity", "embedded systems", "robotics", "cad",
    "mechanical design", "circuit design", "nlp", "spacy", "nltk",
    # Design / arts
    "figma", "ui design", "ux research", "prototyping", "wireframing",
    "graphic design", "illustration", "painting", "sculpture", "photography",
    "videography", "video editing", "animation", "3d modeling", "music theory",
    "singing", "instrument performance", "acting", "dance", "creative writing",
    "screenwriting", "fashion design", "interior design",
    # Commerce / business
    "accounting", "bookkeeping", "auditing", "taxation", "finance",
    "financial analysis", "investment banking", "stock market analysis",
    "economics", "marketing", "digital marketing", "sales", "business analytics",
    "entrepreneurship", "supply chain management", "human resources",
    "project management", "operations management", "e-commerce",
    # Science
    "biology", "chemistry", "physics", "botany", "zoology", "genetics",
    "microbiology", "biotechnology", "environmental science", "geology",
    "astronomy", "lab research", "clinical research", "pharmacology",
    # Medicine / health
    "anatomy", "physiology", "nursing", "pharmacy", "surgery", "dentistry",
    "physiotherapy", "nutrition", "public health", "psychology", "counseling",
    # Law / humanities / social science
    "law", "constitutional law", "criminal law", "corporate law",
    "public speaking", "debate", "history", "political science", "sociology",
    "philosophy", "journalism", "content writing", "editing", "translation",
    "linguistics", "teaching", "curriculum design",
    # Soft / general
    "communication", "roadmapping", "agile", "stakeholder management",
    "analytics", "mlops", "api design", "scripting", "leadership",
    "critical thinking", "problem solving", "research methodology",
]

from spacy.matcher import PhraseMatcher
_matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
_matcher.add("SKILL", [nlp.make_doc(s) for s in SKILL_VOCAB])


def extract_skills(text: str):
    """Return the list of known skills mentioned in free text."""
    doc = nlp(text)
    matches = _matcher(doc)
    found = {doc[start:end].text.lower() for _, start, end in matches}
    return sorted(found)


def preprocess(text: str) -> str:
    """Lowercase, strip punctuation, tokenize, remove stopwords, lemmatize."""
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text.lower())
    tokens = nltk.word_tokenize(text)
    cleaned = [lemmatizer.lemmatize(t) for t in tokens if t not in STOP_WORDS and t.strip()]
    return " ".join(cleaned)


class IntentClassifier:
    """TF-IDF + LinearSVC intent classifier trained from intents.json."""

    def __init__(self, intents_path=None):
        intents_path = intents_path or os.path.join(BASE_DIR, "intents.json")
        with open(intents_path, "r", encoding="utf-8") as f:
            self.data = json.load(f)["intents"]
        if not isinstance(self.data, list) or not self.data:
            raise ValueError("intents.json must contain a non-empty 'intents' list")

        X, y = [], []
        self.responses = {}
        for intent in self.data:
            tag = intent.get("tag")
            patterns = intent.get("patterns")
            responses = intent.get("responses")
            if not isinstance(tag, str) or not tag or tag in self.responses:
                raise ValueError("Each intent must have a unique, non-empty tag")
            if not isinstance(patterns, list):
                raise ValueError(f"Intent '{tag}' must have a patterns list")
            if not isinstance(responses, list) or not responses or not all(
                isinstance(response, str) and response.strip() for response in responses
            ):
                raise ValueError(f"Intent '{tag}' must have non-empty text responses")
            if tag != "fallback" and not patterns:
                raise ValueError(f"Intent '{tag}' must have at least one training pattern")
            self.responses[tag] = responses
            for pattern in patterns:
                if not isinstance(pattern, str) or not pattern.strip():
                    raise ValueError(f"Intent '{tag}' contains an empty or invalid pattern")
                X.append(preprocess(pattern))
                y.append(intent["tag"])

        if not X:
            raise ValueError("No training patterns found in intents.json")

        self.vectorizer = TfidfVectorizer()
        X_vec = self.vectorizer.fit_transform(X)
        self.clf = LinearSVC()
        self.clf.fit(X_vec, y)

    def predict(self, text: str, confidence_floor: float = 0.15):
        clean = preprocess(text)
        if not clean.strip():
            return "fallback", 0.0
        vec = self.vectorizer.transform([clean])
        # LinearSVC doesn't give probabilities natively; use decision_function
        # margins as a rough confidence proxy.
        tag = self.clf.predict(vec)[0]
        margins = self.clf.decision_function(vec)[0]
        margin = float(np.max(margins)) if hasattr(margins, "__len__") else float(margins)
        if margin < confidence_floor:
            return "fallback", margin
        return tag, margin

    def respond(self, text: str):
        tag, confidence = self.predict(text)
        reply = random.choice(self.responses.get(tag, self.responses["fallback"]))
        return reply, tag, confidence


class CareerRecommender:
    """Recommends career paths by matching a skill set against required_skills
    of each career path, using TF-IDF over skill strings + cosine similarity."""

    def __init__(self, career_paths):
        # career_paths: list of dicts with 'title', 'required_skills' (list[str])
        self.career_paths = career_paths
        self.corpus = [" ".join(cp["required_skills"]) for cp in career_paths]
        self.vectorizer = TfidfVectorizer()
        self.matrix = self.vectorizer.fit_transform(self.corpus)

   
    def recommend(self, user_skills, top_n=3):
        if not user_skills:
            return []

        user_skill_set = {s.lower() for s in user_skills}
        query = " ".join(user_skills)

        query_vec = self.vectorizer.transform([query])
        sims = cosine_similarity(query_vec, self.matrix).flatten()

        results = []

        for idx, cp in enumerate(self.career_paths):
            required = cp.get("required_skills", [])

            matched = [
                s for s in required
                if s.lower() in user_skill_set
            ]

            missing = [
                s for s in required
                if s.lower() not in user_skill_set
            ]

            coverage = (
                len(matched) / len(required) * 100
                if required else 0
            )

            results.append({
                "title": cp["title"],
                "match_score": round(coverage, 1),
                "similarity_score": round(float(sims[idx]) * 100, 1),
                "matched_skills": matched,
                "missing_skills": missing,
                "description": cp.get("description", ""),
                "avg_salary_range": cp.get("avg_salary_range", ""),
            })

        results.sort(
            key=lambda item: (
                item["match_score"],
                item["similarity_score"]
            ),
            reverse=True
        )

        return results[:top_n]
