"""
Carrevo Knowledge Engine.
Intelligent local educational, career, skill, and roadmap retrieval system.
Provides rich, structured responses across all supported courses, careers, and roadmaps
without requiring an external API key.
"""

import re
from typing import Dict, Any, Optional, Tuple

from .courses_data import COURSES_DATA
from .careers_data import CAREERS_DATA
from .roadmaps_data import ROADMAPS_DATA
from .assistance_data import ASSISTANCE_DATA


class KnowledgeEngine:
    def __init__(self):
        self.courses = COURSES_DATA
        self.careers = CAREERS_DATA
        self.roadmaps = ROADMAPS_DATA
        self.assistance = ASSISTANCE_DATA
        # Session context memory: session_id -> { "last_course": str, "last_career": str, "last_topic": str }
        self.session_contexts: Dict[str, Dict[str, str]] = {}

    def get_session_context(self, session_id: str) -> Dict[str, str]:
        if session_id not in self.session_contexts:
            self.session_contexts[session_id] = {}
        return self.session_contexts[session_id]

    def update_session_context(self, session_id: str, key: str, value: str):
        if session_id:
            ctx = self.get_session_context(session_id)
            ctx[key] = value

    def find_matching_course(self, query: str) -> Optional[Dict[str, Any]]:
        q = query.lower()

        # Check full course names first (longest name first)
        for key, course in sorted(self.courses.items(), key=lambda x: len(x[1]["name"]), reverse=True):
            if course["name"].lower() in q:
                return course

        # Aliases / synonyms (longest alias first)
        synonyms = [
            ("react.js", "react"), ("reactjs", "react"), ("react", "react"),
            ("node.js", "nodejs"), ("nodejs", "nodejs"), ("node", "nodejs"),
            ("javascript", "javascript"), ("js", "javascript"),
            ("typescript", "typescript"), ("ts", "typescript"),
            ("python", "python"), ("py", "python"),
            ("c plus plus", "cpp"), ("c++", "cpp"), ("cpp", "cpp"),
            ("c sharp", "csharp"), ("c#", "csharp"), ("csharp", "csharp"), (".net", "csharp"), ("dotnet", "csharp"),
            ("c lang", "c"), ("c programming", "c"),
            ("html5", "html"), ("html", "html"),
            ("css3", "css"), ("css", "css"),
            ("golang", "go"), ("go language", "go"), ("go lang", "go"), ("learn go", "go"),
            ("rust lang", "rust"), ("rust language", "rust"), ("rust", "rust"),
            ("php", "php"), ("laravel", "php"),
            ("kotlin", "kotlin"), ("android dev", "kotlin"), ("android development", "kotlin"),
            ("swiftui", "swift"), ("swift", "swift"), ("ios dev", "swift"), ("ios development", "swift"),
            ("flutter", "flutter"), ("dart", "flutter"),
            ("react native", "react_native"),
            ("vue.js", "vue"), ("vuejs", "vue"), ("vue 3", "vue"), ("vue", "vue"),
            ("angular.js", "angular"), ("angularjs", "angular"), ("angular", "angular"),
            ("django rest framework", "django"), ("django", "django"), ("drf", "django"),
            ("flask", "flask"),
            ("mongodb", "mongodb"), ("nosql", "mongodb"), ("mongo", "mongodb"),
            ("postgresql", "postgresql"), ("postgres", "postgresql"), ("mysql", "sql"), ("dbms", "sql"), ("database", "sql"), ("sql", "sql"),
            ("data structures", "dsa"), ("data structure", "dsa"), ("algorithms", "dsa"), ("algorithm", "dsa"), ("dsa", "dsa"),
            ("git and github", "git"), ("github", "git"), ("git", "git"), ("version control", "git"),
            ("devops & ci/cd", "devops"), ("devops", "devops"), ("docker", "devops"), ("ci/cd", "devops"), ("ci cd", "devops"), ("kubernetes", "devops"),
            ("cloud computing", "cloud_computing"), ("aws cloud", "cloud_computing"), ("aws", "cloud_computing"), ("azure", "cloud_computing"), ("gcp", "cloud_computing"),
            ("operating systems", "operating_systems"), ("operating system", "operating_systems"), ("os concepts", "operating_systems"), ("linux administration", "operating_systems"), ("linux", "operating_systems"),
            ("computer networks", "computer_networks"), ("networking", "computer_networks"), ("tcp/ip", "computer_networks"),
            ("system design", "system_design"), ("software architecture", "system_design"),
            ("deep learning", "deep_learning"), ("neural networks", "deep_learning"), ("pytorch", "deep_learning"), ("tensorflow", "deep_learning"),
            ("artificial intelligence", "generative_ai"), ("generative ai", "generative_ai"), ("genai", "generative_ai"), ("llm", "generative_ai"), ("ai", "generative_ai"),
            ("machine learning", "machine_learning"), ("ml", "machine_learning"),
            ("power bi", "power_bi"), ("powerbi", "power_bi"), ("dax", "power_bi"),
            ("tableau", "data_analytics"), ("data analytics", "data_analytics"), ("analytics", "data_analytics"),
            ("microsoft excel", "excel"), ("ms excel", "excel"), ("excel", "excel"),
            ("statistics", "statistics"), ("probability", "statistics"),
            ("agile and scrum", "project_management"), ("project management", "project_management"), ("agile", "project_management"), ("scrum", "project_management"),
            ("computer fundamentals", "computer_fundamentals"), ("computer basics", "computer_fundamentals"),
            ("ui/ux", "ui_ux_design"), ("ui ux", "ui_ux_design"), ("ui design", "ui_ux_design"), ("ux design", "ui_ux_design"), ("figma", "ui_ux_design"),
            ("cybersecurity", "cybersecurity"), ("cyber security", "cybersecurity"), ("infosec", "cybersecurity"),
            ("communication skills", "communication_skills"), ("communication", "communication_skills"), ("soft skills", "communication_skills")
        ]
        synonyms.sort(key=lambda x: len(x[0]), reverse=True)

        for phrase, target in synonyms:
            pattern = rf"(^|\W){re.escape(phrase)}(\W|$)"
            if re.search(pattern, q):
                return self.courses.get(target)

        # Word boundary match on keys (excluding single char 'c' and common verb 'go')
        for key, course in sorted(self.courses.items(), key=lambda x: len(x[0]), reverse=True):
            if key == "c":
                if re.search(r"\bc\b", q) and not any(w in q for w in ["react", "css", "etc", "can", "career", "c#", "c++"]):
                    return course
            elif key == "go":
                if re.search(r"\b(golang|go\s*lang|go\s*language|learn\s*go|code\s*in\s*go)\b", q):
                    return course
            else:
                if re.search(rf"\b{re.escape(key)}\b", q):
                    return course

        return None

    @staticmethod
    def _has_phrase(q: str, phrase: str) -> bool:
        return bool(re.search(rf"(?:^|\W){re.escape(phrase)}(?:\W|$)", q))

    def find_matching_career(self, query: str) -> Optional[Dict[str, Any]]:
        q = query.lower()
        for key, career in sorted(self.careers.items(), key=lambda x: len(x[1]["title"]), reverse=True):
            if self._has_phrase(q, key.replace("_", " ")) or self._has_phrase(q, career["title"].lower()):
                return career

        # Career aliases (checked with word boundaries, longest match first)
        career_aliases = [
            ("mobile app developer", "mobile_app_developer"),
            ("software engineer", "software_developer"),
            ("database administrator", "database_administrator"),
            ("android developer", "mobile_app_developer"),
            ("ios developer", "mobile_app_developer"),
            ("mobile developer", "mobile_app_developer"),
            ("python developer", "python_developer"),
            ("security analyst", "cybersecurity_analyst"),
            ("product manager", "product_manager"),
            ("data scientist", "data_scientist"),
            ("data analyst", "data_analyst"),
            ("cloud engineer", "cloud_engineer"),
            ("test engineer", "qa_test_engineer"),
            ("qa engineer", "qa_test_engineer"),
            ("qa tester", "qa_test_engineer"),
            ("ai engineer", "ai_engineer"),
            ("ml engineer", "ai_engineer"),
            ("ui designer", "ui_ux_designer"),
            ("ux designer", "ui_ux_designer"),
            ("full stack", "full_stack_developer"),
            ("fullstack", "full_stack_developer"),
            ("frontend", "frontend_developer"),
            ("front end", "frontend_developer"),
            ("backend", "backend_developer"),
            ("back end", "backend_developer"),
            ("web dev", "frontend_developer"),
            ("programmer", "software_developer"),
            ("coder", "software_developer"),
            ("analyst", "data_analyst"),
            ("devops", "devops_engineer"),
            ("cloud", "cloud_engineer"),
            ("dba", "database_administrator"),
        ]
        for alias, target in career_aliases:
            if self._has_phrase(q, alias) and target in self.careers:
                return self.careers[target]

        return None

    def find_matching_roadmap(self, query: str) -> Optional[Dict[str, Any]]:
        q = query.lower()
        for key, roadmap in sorted(self.roadmaps.items(), key=lambda x: len(x[1]["career"]), reverse=True):
            if self._has_phrase(q, key.replace("_", " ")) or self._has_phrase(q, roadmap["career"].lower()):
                return roadmap

        aliases = [
            ("artificial intelligence", "ai_engineer"),
            ("machine learning", "ai_engineer"),
            ("generative ai", "ai_engineer"),
            ("react native", "mobile_developer"),
            ("data scientist", "data_scientist"),
            ("data science", "data_scientist"),
            ("data analyst", "data_analyst"),
            ("full stack", "full_stack_developer"),
            ("fullstack", "full_stack_developer"),
            ("front end", "frontend_developer"),
            ("back end", "backend_developer"),
            ("ui design", "ui_ux_designer"),
            ("ux design", "ui_ux_designer"),
            ("infrastructure", "devops_engineer"),
            ("ai engineer", "ai_engineer"),
            ("analytics", "data_analyst"),
            ("cybersecurity", "cybersecurity_analyst"),
            ("frontend", "frontend_developer"),
            ("backend", "backend_developer"),
            ("android", "mobile_developer"),
            ("flutter", "mobile_developer"),
            ("designer", "ui_ux_designer"),
            ("security", "cybersecurity_analyst"),
            ("python", "python_developer"),
            ("devops", "devops_engineer"),
            ("mobile", "mobile_developer"),
            ("cloud", "devops_engineer"),
            ("ui/ux", "ui_ux_designer"),
            ("ui ux", "ui_ux_designer"),
            ("figma", "ui_ux_designer"),
            ("server", "backend_developer"),
            ("cyber", "cybersecurity_analyst"),
            ("web", "frontend_developer"),
            ("ai", "ai_engineer"),
        ]
        for alias, target in aliases:
            if self._has_phrase(q, alias) and target in self.roadmaps:
                return self.roadmaps[target]

        return None

    def query(self, text: str, session_id: str = "") -> Tuple[Optional[str], Optional[str], Optional[Dict[str, Any]]]:
        """
        Processes a user question locally.
        Returns: (response_text, intent_tag, extra_data)
        """
        q = text.lower().strip()
        ctx = self.get_session_context(session_id)

        # -------------------------------------------------------------------
        # 1. Skill Assessment & Career Suitability (Highest Priority)
        # -------------------------------------------------------------------
        skill_assessment_triggers = [
            "assess my skill", "assess my abilities", "evaluate my skill", "skill assessment",
            "skill check", "skill gap", "what career suits me", "which career for me",
            "career for me", "what am i good at", "am i ready for", "skills i have",
            "my skills are", "check my skills", "suggest career", "career suggestion",
            "based on my skills", "recommend career"
        ]
        if any(trigger in q for trigger in skill_assessment_triggers):
            from nlp_engine import extract_skills, CareerRecommender
            detected_skills = extract_skills(text)
            if not detected_skills:
                # Also check common simple skill mentions that spaCy might miss
                common_tokens = [
                    "python", "sql", "excel", "javascript", "react", "html", "css", "c++", "java",
                    "figma", "docker", "linux", "machine learning", "teaching", "nursing",
                    "accounting", "finance", "marketing", "fashion design", "graphic design",
                    "communication", "public speaking", "law", "agriculture", "psychology",
                ]
                detected_skills = [t for t in common_tokens if t in q]

            if not detected_skills:
                reply = [
                    "### 🎯 Skill Assessment & Career Suitability\n",
                    "Tell me about your skills, subjects, education, practical experience, or interests in any field.\n",
                    "**Examples:**",
                    "- *'Assess my skills: teaching, communication, and lesson planning'*",
                    "- *'I have studied accounting and Excel'*",
                    "- *'I know Python, SQL, and data visualization'*",
                    "\nI can help identify strengths and useful next steps across professional and educational fields."
                ]
                return "\n".join(reply), "skill_assessment_prompt", {"type": "skill_assessment", "skills": []}

            # Build career catalog list for recommender
            careers_list = [
                {
                    "title": c["title"],
                    "description": c.get("description", ""),
                    "required_skills": c.get("required_skills", []),
                    "avg_salary_range": c.get("avg_salary_range", "Competitive")
                }
                for c in self.careers.values()
            ]
            recommender = CareerRecommender(careers_list)
            recommendations = recommender.recommend(detected_skills, top_n=3)

            reply_lines = [
                "### 🎯 Personalised Skill Assessment & Career Match\n",
                f"**Identified Skills**: {', '.join(s.title() for s in detected_skills)}\n"
            ]
            if recommendations:
                reply_lines.append("#### 🏆 Top Matched Career Opportunities:\n")
                for r in recommendations:
                    matched = r.get("matched_skills", [])
                    missing = r.get("missing_skills", [])
                    salary = r.get("avg_salary_range", "")
                    salary_str = f" | Est. Salary: **{salary}**" if salary else ""
                    reply_lines.append(f"**{r['title']}** — `{r['match_score']}% Match`{salary_str}")
                    reply_lines.append(f"{r.get('description', '')}")
                    if matched:
                        reply_lines.append(f"- ✅ **Skills You Have**: {', '.join(s.title() for s in matched)}")
                    if missing:
                        reply_lines.append(f"- 📚 **Skills to Learn Next**: {', '.join(s.title() for s in missing)}")
                    reply_lines.append("")

            reply_lines.append("#### 💡 Next Career Steps:")
            reply_lines.append("- Build relevant practical experience or work samples; a portfolio is useful only where the profession calls for one.")
            reply_lines.append("- Close the identified skill gaps using Carrevo's step-by-step roadmaps.")
            reply_lines.append("- Use the Learning Roadmaps page to enter your chosen career, including custom fields.")

            return "\n".join(reply_lines), "skill_assessment", {
                "type": "skill_assessment",
                "skills": detected_skills,
                "recommendations": recommendations
            }

        # -------------------------------------------------------------------
        # 2. Interactive MCQ Quiz Intent
        # -------------------------------------------------------------------
        quiz_triggers = [
            "quiz me", "take a quiz", "start quiz", "launch quiz", "practice quiz",
            "test my knowledge", "test me on", "give me a quiz", "mcq test",
            "mcq quiz", "multiple choice", "take quiz"
        ]
        if any(trigger in q for trigger in quiz_triggers):
            reply = [
                "### 🧩 Skills & Knowledge Quiz\n",
                "Carrevo can build quizzes for subjects and professions across education, healthcare, business, creative work, technology, and other fields.\n",
                "Enter any topic—such as nursing, teaching aptitude, accounting, English, fashion design, agriculture, or Python—on the **Skills & Knowledge Quiz** page.",
                "Choose a difficulty and question count, then review your score, explanations, strengths, and areas to practice."
            ]
            return "\n".join(reply), "quiz_intent", {"type": "quiz_trigger"}

        # -------------------------------------------------------------------
        # 3. Research & Current Trends Inquiries
        # -------------------------------------------------------------------
        research_triggers = [
            "research on", "latest research", "recent papers", "academic papers",
            "news about", "current trends in", "latest trends", "industry trends"
        ]
        if any(trigger in q for trigger in research_triggers):
            reply = [
                "### 🔬 Research & Industry Trends\n",
                "Here is guidance on exploring industry research and current advancements:\n",
                "#### 🌐 Operating Modes Context:",
                "- **Local Mode (Active)**: Carrevo provides structured educational guidance, syllabuses, roadmaps, and career insights without external API dependencies.",
                "- **Enhanced API Mode**: When configured with a `GOOGLE_API_KEY` and `GOOGLE_CSE_ID` in `.env`, Carrevo searches verified academic and industry web resources with clickable citations.\n",
                "#### 📚 Verified Research Gateways:",
                "- [arXiv.org](https://arxiv.org) — Open-access computer science and AI preprints",
                "- [Google Scholar](https://scholar.google.com) — Academic papers and citations",
                "- [Papers With Code](https://paperswithcode.com) — ML research paired with code implementations",
                "- [ACM Digital Library](https://dl.acm.org) — Peer-reviewed computing research",
                "\n*Tip: Ask 'Teach me [topic]' or 'Career guide for [role]' for instant comprehensive local guidance!*"
            ]
            return "\n".join(reply), "research_local", {"type": "research"}

        # -------------------------------------------------------------------
        # 4. Resume Generation & Assistance Queries
        # -------------------------------------------------------------------
        if any(w in q for w in ["resume", "cv", "curriculum vitae"]):
            generate_triggers = [
                "generate", "create", "make", "write", "build", "draft",
                "template", "sample", "example", "fresher resume", "fresher cv"
            ]
            is_generate = any(t in q for t in generate_triggers)

            role_keywords = {
                "fashion designer": "Fashion Designer", "graphic designer": "Graphic Designer",
                "interior designer": "Interior Designer", "social worker": "Social Worker",
                "digital marketing": "Digital Marketing Specialist", "sales executive": "Sales Executive",
                "civil engineer": "Civil Engineer", "mechanical engineer": "Mechanical Engineer",
                "teacher": "Teacher", "teaching": "Teacher", "nurse": "Nurse", "nursing": "Nurse",
                "accountant": "Accountant", "accounting": "Accountant", "pharmacist": "Pharmacist",
                "pharmacy": "Pharmacist", "marketing": "Marketing Specialist", "lawyer": "Lawyer",
                "journalist": "Journalist", "banker": "Banking Professional", "banking": "Banking Professional",
                "hospitality": "Hospitality Professional", "agriculture": "Agriculture Professional",
                "python developer": "Python Developer", "python": "Python Developer",
                "frontend": "Frontend Developer", "front end": "Frontend Developer",
                "backend": "Backend Developer", "back end": "Backend Developer",
                "full stack": "Full Stack Developer", "fullstack": "Full Stack Developer",
                "data analyst": "Data Analyst", "data scientist": "Data Scientist",
                "machine learning": "Machine Learning Engineer", "ml engineer": "Machine Learning Engineer",
                "ai engineer": "AI & Generative AI Engineer", "devops": "DevOps Engineer",
                "cloud": "Cloud Solutions Engineer", "mobile": "Mobile App Developer",
                "qa": "QA Automation Engineer", "ui ux": "UI/UX Designer", "ui/ux": "UI/UX Designer",
                "software engineer": "Software Developer", "software developer": "Software Developer"
            }
            detected_role = None
            for kw, rname in role_keywords.items():
                if kw in q:
                    detected_role = rname
                    break

            if is_generate or detected_role:
                target_role = detected_role or "your target role"
                skills_map = {
                    "Teacher": "Subject knowledge: [subjects]\nTeaching practice: [lesson planning, classroom management, assessment]\nProfessional skills: [communication, inclusion, safeguarding training if applicable]",
                    "Nurse": "Relevant qualifications: [exact qualification and registration status]\nClinical experience: [placements or supervised experience]\nProfessional skills: [patient communication, teamwork, documentation]",
                    "Accountant": "Accounting: [bookkeeping, financial reporting, audit]\nTools: [Excel or accounting software actually used]\nProfessional skills: [accuracy, analysis, ethics]",
                    "Pharmacist": "Relevant qualifications: [exact qualification and registration status]\nKnowledge: [pharmacy topics actually studied]\nProfessional skills: [communication, accuracy, patient safety]",
                    "Fashion Designer": "Design skills: [garment construction, illustration, textiles]\nTools: [design tools actually used]\nPortfolio: [selected work and process]",
                    "Graphic Designer": "Design skills: [typography, layout, branding, illustration]\nTools: [design software actually used]\nPortfolio: [selected work and process]",
                    "Interior Designer": "Design skills: [space planning, materials, lighting]\nTools: [CAD or visualization tools actually used]\nPortfolio: [selected work and process]",
                    "Digital Marketing Specialist": "Marketing: [content, SEO, social media, campaign planning]\nAnalytics: [tools and methods actually used]\nPortfolio: [campaigns or sample work]",
                    "Marketing Specialist": "Marketing: [research, campaign planning, communications]\nTools: [analytics or content tools actually used]\nProfessional skills: [writing, collaboration, organization]",
                    "Sales Executive": "Sales: [customer discovery, product knowledge, account support]\nTools: [CRM tools actually used]\nProfessional skills: [communication, listening, negotiation]",
                    "Lawyer": "Relevant qualifications: [exact qualification and jurisdiction]\nPractice areas: [areas studied or worked in]\nProfessional skills: [research, writing, advocacy]",
                    "Journalist": "Reporting: [research, interviewing, fact-checking]\nMedia: [writing, audio, video, or digital publishing]\nPortfolio: [published work or samples]",
                    "Social Worker": "Relevant qualifications: [exact qualification and registration status]\nExperience: [placements or community work]\nProfessional skills: [communication, safeguarding, case documentation]",
                    "Banking Professional": "Knowledge: [banking, finance, customer service]\nTools: [systems actually used]\nProfessional skills: [accuracy, compliance awareness, communication]",
                    "Hospitality Professional": "Experience: [guest service, operations, events]\nTools: [systems actually used]\nProfessional skills: [communication, teamwork, service]",
                    "Agriculture Professional": "Knowledge: [crop, animal, soil, or agribusiness topics]\nPractical experience: [field or laboratory work]\nProfessional skills: [observation, safety, communication]",
                    "Python Developer": "Languages: Python, SQL\nFrameworks: Flask, Django, FastAPI\nTools: Git, VS Code, Postman, Docker\nDatabases: PostgreSQL, SQLite",
                    "Frontend Developer": "Languages: HTML5, CSS3, JavaScript (ES6+), TypeScript\nFrameworks: React.js, Tailwind CSS\nTools: Git, VS Code, Figma, Chrome DevTools",
                    "Backend Developer": "Languages: Python / Node.js, SQL\nFrameworks: Flask, Express.js, Django\nTools: Docker, Postman, Git, pgAdmin\nDatabases: PostgreSQL, Redis",
                    "Full Stack Developer": "Languages: HTML, CSS, JavaScript, Python / TypeScript\nFrameworks: React.js, Node.js / Flask\nTools: Git, Docker, Postman, VS Code\nDatabases: PostgreSQL, MongoDB",
                    "Data Analyst": "Languages: Python, SQL\nLibraries: Pandas, NumPy, Matplotlib, Seaborn\nTools: Microsoft Excel (Advanced), Power BI, Tableau, Jupyter\nDatabases: PostgreSQL",
                    "Data Scientist": "Languages: Python, SQL, R\nLibraries: Scikit-Learn, Pandas, NumPy, Statsmodels\nTools: Jupyter Notebook, Git, Docker\nConcepts: Machine Learning, A/B Testing",
                    "Machine Learning Engineer": "Languages: Python, C++\nFrameworks: PyTorch, TensorFlow, Scikit-Learn\nTools: Docker, Git, MLflow, Linux",
                    "AI & Generative AI Engineer": "Languages: Python\nFrameworks: LangChain, LlamaIndex, OpenAI/Gemini SDK\nTools: ChromaDB, Pinecone, Docker, Jupyter",
                    "DevOps Engineer": "Tools: Docker, Kubernetes, GitHub Actions, Terraform\nLanguages: Bash, Python\nCloud: AWS / Azure Fundamentals\nOS: Linux (Ubuntu/Debian)",
                    "Cloud Solutions Engineer": "Cloud Platforms: AWS / Azure / GCP Fundamentals\nTools: Terraform, Docker, CloudWatch\nConcepts: IAM, VPC Networking, EC2/S3, High Availability",
                    "Mobile App Developer": "Languages: Dart, TypeScript, Kotlin\nFrameworks: Flutter, React Native\nTools: Android Studio, VS Code, Firebase, Git",
                    "QA Automation Engineer": "Tools: Playwright, Cypress, Selenium, Postman, JMeter\nLanguages: JavaScript / Python\nConcepts: Test Automation, API Testing, CI/CD Integration",
                    "UI/UX Designer": "Design Tools: Figma, FigJam, Adobe XD\nSkills: Wireframing, Prototyping, Usability Testing, Design Systems\nFoundations: Typography, Color Theory, HTML/CSS Basics",
                    "Software Developer": "Languages: Python / Java / C++, SQL\nConcepts: OOP, Data Structures & Algorithms, REST APIs\nTools: Git, VS Code, Postman, Linux"
                }

                reply = [
                    f"### 📄 Resume Template — {target_role}\n",
                    "> ⚠️ **Important Guidance:**",
                    "> - Replace all `[bracketed placeholders]` with your authentic personal details.",
                    "> - **Never fabricate** company names, metrics, or years of experience.",
                    "> - Highlight coursework, academic mini-projects, hackathons, and certifications honestly.\n",
                    "```text",
                    "[YOUR FULL NAME]",
                    "[City, State, India] | [your.email@example.com] | [+91-XXXXXXXXXX]",
                    "[LinkedIn, portfolio, professional profile, or work sample links where relevant]",
                    "",
                    "CAREER OBJECTIVE",
                    "───────────────────────────────────────────────────────────────────",
                    f"Motivated candidate seeking a {target_role} role, bringing relevant education, experience, and strengths.",
                    "Describe your genuine background and the value you can bring to the role.",
                    "",
                    "EDUCATION",
                    "───────────────────────────────────────────────────────────────────",
                    "[Relevant degree, diploma, school education, apprenticeship, or training]",
                    "[Institution name, location]                        [Completion date]",
                    "Result or qualification: [include only when useful and accurate]",
                    "",
                    "RELEVANT SKILLS & QUALIFICATIONS",
                    "───────────────────────────────────────────────────────────────────",
                    skills_map.get(target_role, "[Role-specific knowledge, practical skills, tools, and qualifications you genuinely have]"),
                    "",
                    "SELECTED PRACTICE, PROJECTS, OR PORTFOLIO (when relevant)",
                    "───────────────────────────────────────────────────────────────────",
                    "1. [Work sample, lesson plan, design portfolio item, case study, or project relevant to the role]",
                    "   • Purpose and your contribution: [describe accurately]",
                    "   • Tools, methods, or outcomes: [include only verified details]",
                    "   • Portfolio or reference: [link, if relevant]",
                    "",
                    "2. [Optional second relevant work sample]",
                    "   • Contribution and result: [use truthful, specific details]",
                    "",
                    "WORK, PLACEMENT, OR PRACTICAL EXPERIENCE (include only what applies)",
                    "───────────────────────────────────────────────────────────────────",
                    "[Role, placement, internship, volunteering, or supervised practice]",
                    "[Organisation, location, and dates]",
                    "   • [Responsibility and outcome; never invent metrics or duties]",
                    "",
                    "CERTIFICATIONS, REGISTRATION, OR ACHIEVEMENTS (where applicable)",
                    "───────────────────────────────────────────────────────────────────",
                    "• [Exact qualification or certification, awarding body, and date]",
                    "• [Include registration only when currently held and verifiable]",
                    "",
                    "LANGUAGES",
                    "───────────────────────────────────────────────────────────────────",
                    "English (Professional Working) | Hindi (Fluent) | [Regional Language]",
                    "```",
                    "\n#### 💡 Action Steps to Finalize:",
                    "1. Copy the template above into a clean Google Doc or Microsoft Word document.",
                    "2. Replace every bracketed placeholder with your authentic achievements.",
                    "3. Follow the employer's requested format and keep the layout readable and accurate."
                ]
                return "\n".join(reply), "resume_template", {"type": "assistance", "category": "resume", "role": target_role}

            # General resume tips fallback
            res_data = self.assistance["resume"]
            reply = [
                f"### 📄 {res_data['title']}\n",
                "Here are proven, industry-standard guidelines to build a standout fresher resume:\n",
                "#### 💡 Core Principles for Beginners:",
            ]
            for tip in res_data["beginner_tips"]:
                reply.append(f"- {tip}")
            reply.append("\n#### 🎯 Describing Relevant Experience:")
            reply.append(f"> {res_data['project_bullet_formula']}")
            reply.append("\n#### ⚡ Strong Action Verbs:")
            reply.append(", ".join(f"`{v}`" for v in res_data["action_verbs"][:10]))
            reply.append("\n\n#### 📌 Recommended Section Breakdown:")
            reply.append(f"- **Summary**: {res_data['sample_sections']['summary']}")
            reply.append(f"- **Projects Sample**:\n```\n{res_data['sample_sections']['projects_template']}\n```")
            reply.append("\n*Tip: Ask for a resume draft for your target profession. Share only accurate details; unknown facts should remain placeholders.*")
            return "\n".join(reply), "resume_tips", {"type": "assistance", "category": "resume"}

        # -------------------------------------------------------------------
        # 5. Technical & Behavioral Interview Preparation Queries
        # -------------------------------------------------------------------
        if any(w in q for w in ["interview", "hr question", "technical interview", "interview question", "interview prep", "interview preparation"]):
            role_tech_qa = {
                "python": [
                    ("What is the difference between a list and a tuple in Python?", "Lists are mutable (can be changed after creation) and allocate extra memory for growth. Tuples are immutable (fixed once defined), consume less memory, and can be used as dictionary keys when hashable."),
                    ("Explain Python's GIL (Global Interpreter Lock).", "The GIL is a mutex that prevents multiple native OS threads from executing Python bytecode simultaneously in CPython. It ensures thread safety for memory management. For CPU-bound tasks, multiprocessing or C-extensions are used; for I/O-bound tasks, standard multithreading or `asyncio` works efficiently."),
                    ("What are Python decorators and how do they work?", "A decorator is a callable that takes another function as an argument and extends its behavior without modifying the original source code. In Flask, `@login_required` or `@app.route` are quintessential decorator examples."),
                    ("Difference between `is` and `==`?", "`==` compares the equality of values (e.g., `5 == 5.0` is True). `is` compares memory identity (whether both variables point to the exact same object in memory, e.g., `id(a) == id(b)`)."),
                    ("What are Python generators and why use `yield`?", "Generators produce items lazily on demand rather than storing the entire sequence in memory. Using `yield` pauses function execution and maintains state, making generators memory-efficient for large datasets.")
                ],
                "javascript": [
                    ("What is event bubbling in JavaScript?", "Event bubbling is the phase of event propagation where an event triggered on a child DOM element travels upward through its parent elements up to the document root. It can be stopped with `event.stopPropagation()`."),
                    ("Explain `var`, `let`, and `const`.", "`var` is function-scoped and hoisted with `undefined`. `let` and `const` are block-scoped and live in a temporal dead zone until declared. `const` cannot be reassigned after declaration."),
                    ("What is a Promise and how does `async/await` relate?", "A Promise represents an asynchronous operation's future outcome (pending, fulfilled, or rejected). `async/await` is syntactic sugar over Promises that makes asynchronous code look and behave like synchronous code."),
                    ("Difference between `==` and `===`?", "`==` performs abstract type coercion before comparing (e.g., `0 == '0'` is True). `===` is strict equality and requires both value and data type to match exactly (e.g., `0 === '0'` is False). Always use `===`."),
                    ("What is the JavaScript Event Loop?", "The Event Loop manages execution: synchronous code runs on the Call Stack. Asynchronous callbacks (Promises, timers) enter the Microtask Queue and Task Queue, which the Event Loop pushes to the Call Stack once it is empty.")
                ],
                "sql": [
                    ("Difference between INNER JOIN and LEFT JOIN?", "INNER JOIN returns only rows where there is a match in both tables. LEFT JOIN returns all rows from the left table, plus matched rows from the right table (filling NULL for missing right-table columns)."),
                    ("What is the difference between WHERE and HAVING?", "WHERE filters individual rows before any `GROUP BY` aggregation takes place. HAVING filters grouped records after aggregation has been computed."),
                    ("What is a database index and what is its trade-off?", "An index (such as a B-Tree) speeds up `SELECT` search queries on indexed columns. However, it requires additional disk storage and slows down write operations (`INSERT`, `UPDATE`, `DELETE`) because the index tree must be updated."),
                    ("Explain ACID properties in relational databases.", "Atomicity (all operations succeed or entire transaction rolls back), Consistency (data always satisfies schema constraints), Isolation (concurrent transactions execute independently), and Durability (committed data survives crashes).")
                ],
                "data analyst": [
                    ("How do you handle missing values in a dataset?", "Approaches depend on the missingness mechanism: drop rows/columns if missingness is high (>50%), impute with median/mode for numerical/categorical variables, use forward-fill for time-series data, or apply predictive imputation using algorithms (KNN/MICE)."),
                    ("What is the difference between correlation and causation?", "Correlation measures statistical association between two variables (e.g., both increase together). Causation requires that changes in one variable directly produce changes in the other. Correlation alone never implies causation."),
                    ("How do you detect and treat outliers?", "Detect using visual box plots, scatter plots, or statistical metrics like Z-scores (|z| > 3) and IQR (values outside Q1 - 1.5*IQR to Q3 + 1.5*IQR). Treat by investigating data entry errors, applying winsorization/capping, or using robust models.")
                ],
                "machine learning": [
                    ("What is the Bias-Variance tradeoff?", "Bias is error from overly simplistic assumptions (leading to underfitting). Variance is error from extreme sensitivity to training noise (leading to overfitting). The optimal model minimizes total error by balancing both."),
                    ("How do you prevent overfitting in machine learning?", "Use cross-validation (K-Fold), apply regularization (L1 Lasso, L2 Ridge, or Dropout in neural networks), simplify model complexity, gather more diverse training data, or use ensemble methods (Random Forests)."),
                    ("Difference between Precision and Recall?", "Precision measures how many of the positively predicted instances were actually correct (TP / (TP + FP)). Recall measures how many actual positive instances were successfully identified (TP / (TP + FN)).")
                ]
            }

            int_data = self.assistance["interview"]
            reply = [
                f"### 🎙️ {int_data['title']}\n",
                f"#### ⭐ {int_data['star_method']['name']}",
                f"{int_data['star_method']['explanation']}\n"
            ]

            added_technical = False
            for role_key, qa_list in role_tech_qa.items():
                if role_key in q:
                    reply.append(f"#### 🛠️ Essential Technical Questions & Answers — {role_key.title()}:\n")
                    for question, answer in qa_list:
                        reply.append(f"**Q: {question}**")
                        reply.append(f"👉 *Answer*: {answer}\n")
                    added_technical = True
                    break

            if not added_technical:
                reply.append("#### 💬 Common HR & Behavioral Interview Questions & Answers:")
                for item in int_data["hr_questions"]:
                    reply.append(f"**Q: {item['q']}**")
                    reply.append(f"*Approach*: {item['guide']}")
                    reply.append(f"*Sample Answer*: \"{item['sample_answer']}\"\n")

            if added_technical:
                reply.append("#### 🛠️ Technical Interview Best Practices:")
                for tip in int_data["technical_interview_tips"]:
                    reply.append(f"- {tip}")
            else:
                reply.extend([
                    "#### 💡 Interview Preparation Tips:",
                    "- Review the role description and prepare examples that demonstrate relevant knowledge and professional skills.",
                    "- Use the STAR structure for experience-based questions; study, placement, volunteering, or practical examples can be useful.",
                    "- Be clear about what you have done and ask the employer about the role's expectations.",
                ])

            return "\n".join(reply), "interview_tips", {"type": "assistance", "category": "interview"}

        if any(w in q for w in ["internship", "first job", "github profile", "linkedin profile", "portfolio"]):
            intern_data = self.assistance["internship"]
            reply = [
                f"### 🚀 {intern_data['title']}\n",
                "#### 🎯 Strategic Application Guidelines:"
            ]
            for s in intern_data["strategy"]:
                reply.append(f"- {s}")
            reply.append("\n#### 📁 Portfolio & GitHub Checklist:")
            for p in intern_data["portfolio_checklist"]:
                reply.append(f"- ✅ {p}")
            reply.append("\n#### 💼 LinkedIn Profile Optimization:")
            for l in intern_data["linkedin_optimization"]:
                reply.append(f"- {l}")
            return "\n".join(reply), "internship_guidance", {"type": "assistance", "category": "internship"}

        # -------------------------------------------------------------------
        # 2. Roadmap Specific Inquiries
        # -------------------------------------------------------------------
        is_roadmap_query = any(w in q for w in ["roadmap", "learning path", "study plan", "curriculum", "step by step"])
        if is_roadmap_query:
            matched_roadmap = self.find_matching_roadmap(q)
            explicit_ref = any(w in q for w in ["this career", "that career", "for it", "for that", "for this", "same"])
            if not matched_roadmap and explicit_ref and ctx.get("last_career"):
                matched_roadmap = self.find_matching_roadmap(ctx["last_career"])

            if matched_roadmap:
                self.update_session_context(session_id, "last_career", matched_roadmap["career"])
                reply = [
                    f"### 🗺️ {matched_roadmap['title']}",
                    f"**Estimated Duration**: {matched_roadmap['estimated_duration']} | **Category**: {matched_roadmap['category']}\n",
                    f"{matched_roadmap['summary']}\n",
                    "#### 📋 Step-by-Step Learning Milestones:\n"
                ]
                for s in matched_roadmap["steps"]:
                    reply.append(f"**Step {s['step']}: {s['skill'].title()}** ({s['phase']} — ~{s['estimated_time']})")
                    reply.append(f"- *Topics*: {', '.join(s['topics'])}")
                    reply.append(f"- *Tools*: {', '.join(s['required_tools'])}")
                    reply.append(f"- *Practice Project*: {s['practice_project']}\n")

                reply.append("#### 🏆 Recommended Portfolio Projects:")
                for proj in matched_roadmap["portfolio_projects"]:
                    reply.append(f"- 🚀 {proj}")

                reply.append("\n#### 💡 Career & Interview Guidance:")
                for tip in matched_roadmap["interview_prep"]:
                    reply.append(f"- {tip}")

                return "\n".join(reply), "learning_roadmap", {
                    "type": "roadmap",
                    "career": matched_roadmap["career"],
                    "roadmap": matched_roadmap["steps"]
                }

            # General roadmap inquiry without an explicit role: clear stale career context & list options
            ctx.pop("last_career", None)
            available = ", ".join(r["career"] for r in self.roadmaps.values())
            reply = [
                "### 🗺️ Carrevo Learning Roadmaps\n",
                "What career, qualification, course, or skill would you like to learn? You can enter a custom topic, even if it is not in the local catalog.\n",
                f"**Some catalog examples:** {available}\n",
                "**Other examples:** nursing, teaching, accounting, fashion design, digital marketing, civil engineering, or banking preparation."
            ]
            return "\n".join(reply), "roadmap_overview", {"type": "roadmap_list"}

        # -------------------------------------------------------------------
        # 3. Career Specific Inquiries
        # -------------------------------------------------------------------
        is_career_query = any(w in q for w in ["career", "job", "role", "become a", "how to become", "profession", "salary"])
        matched_career = self.find_matching_career(q)
        if matched_career and (is_career_query or not self.find_matching_course(q)):
            self.update_session_context(session_id, "last_career", matched_career["title"])
            reply = [
                f"### 💼 Career Guide: {matched_career['title']}",
                f"**Domain**: {matched_career['category']} | **Typical Salary Range**: {matched_career['avg_salary_range']}\n",
                f"{matched_career['description']}\n",
                "#### 🔑 Key Responsibilities:"
            ]
            for r in matched_career["responsibilities"]:
                reply.append(f"- {r}")

            reply.append(f"\n#### 🛠️ Required Skills & Tools:")
            reply.append(f"- **Core Skills**: {', '.join(s.title() for s in matched_career['required_skills'])}")
            reply.append(f"- **Essential Tools**: {', '.join(matched_career['required_tools'])}")

            reply.append(f"\n#### 🚀 Beginner Entry Path:")
            reply.append(f"{matched_career['beginner_entry_path']}")

            reply.append(f"\n#### 📁 Recommended Portfolio Projects:")
            for proj in matched_career["portfolio_projects"]:
                reply.append(f"- {proj}")

            reply.append(f"\n#### 📝 Resume & Interview Strategy:")
            reply.append(f"- **Resume**: {matched_career['resume_guidance']}")
            reply.append(f"- **Interview Prep**: {matched_career['interview_preparation']}")

            reply.append(f"\n#### 🔄 Related Career Options:")
            reply.append(f"{', '.join(matched_career['related_careers'])}")

            return "\n".join(reply), "career_guidance", {
                "type": "career",
                "career": matched_career["title"],
                "data": matched_career
            }

        # Clear stale context when the user starts a resume/interview/internship topic
        if any(w in q for w in ["resume", "cv", "curriculum vitae", "interview", "internship", "job"]):
            ctx.pop("last_course", None)
            if not any(w in q for w in ["this career", "that career", "it", "same"]):
                ctx.pop("last_career", None)

        # -------------------------------------------------------------------
        # 4. Course / Skill Learning Inquiries
        # -------------------------------------------------------------------
        matched_course = self.find_matching_course(q)
        # Only reuse last_course for genuine follow-up questions with explicit continuation cues
        explicit_course_followup = any(w in q for w in ["give me code", "code example", "show example", "show exercises", "practice exercises", "syntax guide", "for this", "for it"])
        if not matched_course and ctx.get("last_course") and explicit_course_followup:
            matched_course = self.courses.get(ctx["last_course"])

        if matched_course:
            self.update_session_context(session_id, "last_course", matched_course["id"])
            
            # Sub-topic query: Code Example / Syntax
            if any(w in q for w in ["code", "example", "syntax", "snippet", "how to write"]):
                beg = matched_course.get("beginner", {})
                reply = [
                    f"### 💻 Code Example & Syntax: {matched_course['name']}\n",
                    f"**Syntax Pattern:**\n```\n{beg.get('syntax_guide', '')}\n```\n",
                    f"**Working Code Example:**\n```python\n{beg.get('code_example', '')}\n```\n",
                    f"**Expected Output:**\n```\n{beg.get('expected_output', '')}\n```\n",
                    "Try modifying this code and run it in your local environment!"
                ]
                return "\n".join(reply), "course_code_example", {"type": "code", "course": matched_course["name"]}

            # Sub-topic query: Exercises & Projects
            if any(w in q for w in ["exercise", "practice", "assignment", "project", "tasks"]):
                beg = matched_course.get("beginner", {})
                inter = matched_course.get("intermediate", {})
                adv = matched_course.get("advanced", {})
                reply = [
                    f"### 🎯 Hands-On Exercises & Projects: {matched_course['name']}\n",
                    "#### 🟢 Beginner Exercises:"
                ]
                for ex in beg.get("exercises", []):
                    reply.append(f"- [ ] {ex}")
                reply.append("\n#### 🟡 Intermediate Assignments & Mini-Projects:")
                for asgn in inter.get("assignments", []):
                    reply.append(f"- [ ] {asgn}")
                for mp in inter.get("mini_projects", []):
                    reply.append(f"- 🚀 **Mini-Project**: {mp}")
                reply.append("\n#### 🔴 Advanced Major Projects:")
                for maj in adv.get("major_projects", []):
                    reply.append(f"- 🏆 **Major Capstone**: {maj}")
                return "\n".join(reply), "course_exercises", {"type": "exercises", "course": matched_course["name"]}

            # Full Comprehensive Course Guide
            beg = matched_course.get("beginner", {})
            inter = matched_course.get("intermediate", {})
            adv = matched_course.get("advanced", {})
            iqs = matched_course.get("interview_questions", [])

            reply = [
                f"### 📚 {matched_course['name']}",
                f"**Category**: {matched_course['category']} | **Estimated Learning Time**: {matched_course['learning_time']}\n",
                f"**Definition**: {matched_course['definition']}\n",
                f"{matched_course['intro']}\n",
                "#### 🟢 Level 1: Beginner Foundations",
                f"- **Topics**: {', '.join(beg.get('topics', []))}",
                f"- **Core Syntax Guide**:\n```\n{beg.get('syntax_guide', '')}\n```",
                f"- **Working Code Example**:\n```\n{beg.get('code_example', '')}\n```",
                f"- **Expected Output**:\n```\n{beg.get('expected_output', '')}\n```",
                "\n#### 🟡 Level 2: Intermediate Concepts",
                f"- **Topics**: {', '.join(inter.get('topics', []))}",
                f"- **Practice Mini-Projects**: {', '.join(inter.get('mini_projects', []))}",
                "\n#### 🔴 Level 3: Advanced Topics & Architecture",
                f"- **Topics**: {', '.join(adv.get('topics', []))}",
                f"- **Major Projects**: {', '.join(adv.get('major_projects', []))}",
                "\n#### 🎙️ Sample Technical Interview Questions:"
            ]
            for item in iqs[:2]:
                reply.append(f"- **Q: {item['q']}**\n  *A*: {item['a']}")

            reply.append(f"\n#### 📖 Recommended Learning Resources:")
            for res in matched_course.get("learning_resources", []):
                reply.append(f"- {res}")

            reply.append(f"\n👉 **Next Steps**: {matched_course.get('next_steps', ['Keep practicing daily!'])[0]}")

            return "\n".join(reply), "course_learning_content", {
                "type": "course",
                "course": matched_course["name"],
                "data": matched_course
            }

        # -------------------------------------------------------------------
        # 5. General Guidance / Helpful Fallback
        # -------------------------------------------------------------------
        return None, None, None
