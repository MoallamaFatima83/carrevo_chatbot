"""
Carrevo AI Engine — Unified Groq AI Integration (Chat, Built-in Browser Search & Whisper STT).

Uses ONE GROQ_API_KEY for all Groq features:
  1. Ordinary text conversations -> GROQ_CHAT_MODEL (e.g. llama-3.3-70b-versatile)
  2. Live internet research -> GROQ_SEARCH_MODEL (openai/gpt-oss-20b or openai/gpt-oss-120b)
     using Groq's built-in server-side `browser_search` tool
  3. Speech-to-text -> GROQ_WHISPER_MODEL (whisper-large-v3-turbo with whisper-large-v3 fallback)

When GROQ_API_KEY is missing, invalid, or unavailable, Carrevo automatically falls
back to its local NLP & Knowledge Engine without crashing or exposing secrets.
"""

import logging
import os
import re
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"), override=False)

logger = logging.getLogger("carrevo.ai_engine")

GROQ_BASE_URL = "https://api.groq.com/openai/v1"

AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini").lower().strip() or "gemini"
AI_ENABLED = os.getenv("AI_ENABLED", "true").lower().strip() in ("true", "1", "yes", "on")

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
GROQ_CHAT_MODEL = os.getenv("GROQ_CHAT_MODEL", "openai/gpt-oss-120b").strip() or "openai/gpt-oss-120b"
GROQ_SEARCH_MODEL = os.getenv("GROQ_SEARCH_MODEL", "openai/gpt-oss-20b").strip() or "openai/gpt-oss-20b"
GROQ_WHISPER_MODEL = os.getenv("GROQ_WHISPER_MODEL", "whisper-large-v3").strip() or "whisper-large-v3"

# Verified Groq chat, browser_search, and Whisper models
GROQ_CHAT_FALLBACK_MODELS = ("openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b")
GROQ_BROWSER_SEARCH_MODELS = ("openai/gpt-oss-20b", "openai/gpt-oss-120b")
GROQ_WHISPER_MODELS = ("whisper-large-v3", "whisper-large-v3-turbo")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite"

SYSTEM_INSTRUCTION = (
    "You are Carrevo, a cross-disciplinary education, career, course, and professional-skills guidance assistant. "
    "Support users across education and teaching, healthcare, business and commerce, creative fields, "
    "technology, engineering, law, agriculture, hospitality, tourism, government examinations, skilled trades, "
    "social sciences, languages, psychology, public administration, journalism, sales, and other fields. "
    "Treat custom subjects and professions as valid even when they are absent from Carrevo's local catalog. "
    "Do not steer unrelated questions toward programming, IT, or computer science.\n"
    "Guidelines:\n"
    "- Focus directly on the user's LATEST question.\n"
    "- Use prior conversation turns ONLY when the latest question genuinely refers back to them; NEVER force a new or unrelated topic into an earlier topic.\n"
    "- Provide clear, structured, accurate, and practical explanations with examples appropriate to the user's field; include code only when it is relevant.\n"
    "- Use Indian Rupees (₹ / LPA, clearly marked as estimates) when discussing salary expectations in an Indian context.\n"
    "- For regulated education, healthcare, legal, or other licensed professions, distinguish general guidance from official eligibility, accreditation, registration, and licensing requirements. Ask for the jurisdiction when it matters; use official sources when verified, and clearly say when a requirement has not been verified. Never invent fees, eligibility, qualifications, or current rules.\n"
    "- Adapt resumes and learning plans to the profession. Do not make coding, software projects, or technical experience mandatory unless relevant.\n"
    "- When drafting resumes, NEVER invent or fabricate companies, experience, rankings, or numeric metrics; use clear [placeholders] for unknown personal details, dates, and metrics, and remind users not to fabricate experience.\n"
    "- Never invent URLs, sources, or unverified current facts."
)

SEARCH_SYSTEM_INSTRUCTION = (
    SYSTEM_INSTRUCTION + "\n"
    "- Use the available web-search tool to verify current, real-time, or latest information, prioritizing official regulators, institutions, and primary sources for qualifications and licensing.\n"
    "- Summarize findings clearly in your own words rather than copying pages verbatim."
)

WHISPER_TECH_PROMPT = (
    "Indian English education, career, and professional guidance query. "
    "Terms: Python, Flask, Django, frontend, backend, full stack, JavaScript, TypeScript, React, "
    "Node.js, PostgreSQL, SQL, REST API, HTML, CSS, resume, roadmap, developer, internship, AI."
    " Also recognize teaching, nursing, accounting, finance, commerce, law, agriculture, "
    "fashion design, graphic design, marketing, hospitality, psychology, journalism, and languages."
)

MAX_HISTORY_TURNS = 8
MAX_HISTORY_CHARS = 6000

_HALLUCINATION_SILENCE_PHRASES = {
    "thank you", "thank you.", "thanks", "thanks.", "thanks for watching",
    "thanks for watching.", "you", "you.", "bye", "bye.", "subtitle", "subtitles"
}


def _get_groq_key() -> str:
    if GROQ_API_KEY is not None:
        return GROQ_API_KEY.strip()
    return os.getenv("GROQ_API_KEY", "").strip()


def _get_gemini_key() -> str:
    return (
        GEMINI_API_KEY
        or os.getenv("GEMINI_API_KEY", "").strip()
        or os.getenv("GOOGLE_API_KEY", "").strip()
    )


def _get_provider() -> str:
    return (AI_PROVIDER or os.getenv("AI_PROVIDER", "gemini")).lower().strip() or "gemini"


def is_ai_configured() -> bool:
    """Return True if chat AI is enabled and the active provider has an API key."""
    if not AI_ENABLED:
        return False
    provider = _get_provider()
    if provider == "groq":
        return bool(_get_groq_key())
    if provider == "gemini":
        return bool(_get_gemini_key())
    return False


def is_stt_configured() -> bool:
    """Return True if Groq Whisper STT can be used (requires GROQ_API_KEY)."""
    return bool(_get_groq_key())


def is_browser_search_configured() -> bool:
    """Return True if Groq built-in browser_search is enabled via GROQ_API_KEY."""
    return bool(AI_ENABLED and _get_provider() == "groq" and _get_groq_key())


def _resolve_browser_search_models() -> List[str]:
    """
    Return an ordered list of verified browser_search models to try.
    Prevents sending browser_search tools to unsupported Groq models.
    """
    preferred = (GROQ_SEARCH_MODEL or os.getenv("GROQ_SEARCH_MODEL", "")).strip()
    ordered: List[str] = []
    if preferred in GROQ_BROWSER_SEARCH_MODELS:
        ordered.append(preferred)
    elif preferred:
        logger.warning(
            "Configured GROQ_SEARCH_MODEL '%s' is not verified for built-in browser_search; using supported models instead.",
            preferred,
        )
    for model_name in GROQ_BROWSER_SEARCH_MODELS:
        if model_name not in ordered:
            ordered.append(model_name)
    return ordered


def get_ai_status() -> Dict[str, Any]:
    """Return public AI/Search/STT status without ever exposing secret keys."""
    provider = _get_provider()
    configured = is_ai_configured()
    stt_ready = is_stt_configured()
    search_ready = is_browser_search_configured()
    active_model = None
    if configured:
        active_model = GROQ_CHAT_MODEL if provider == "groq" else GEMINI_MODEL

    return {
        "ai_enabled": bool(AI_ENABLED),
        "is_configured": configured,
        "provider": provider if configured else "local",
        "configured_provider": provider,
        "model": active_model,
        "browser_search_configured": search_ready,
        "search_model": _resolve_browser_search_models()[0] if search_ready else None,
        "speech_stt_configured": stt_ready,
        "whisper_model": GROQ_WHISPER_MODEL if stt_ready else None,
        "mode": "ai" if configured else "local",
    }


def _trim_history(conversation_history: Optional[List[Dict[str, Any]]]) -> List[Dict[str, str]]:
    """Keep up to MAX_HISTORY_TURNS recent non-empty messages within MAX_HISTORY_CHARS."""
    if not conversation_history:
        return []
    recent = conversation_history[-MAX_HISTORY_TURNS:]
    trimmed: List[Dict[str, str]] = []
    total_chars = 0
    for turn in reversed(recent):
        if not isinstance(turn, dict):
            continue
        text = (turn.get("message_text") or "").strip()
        if not text:
            continue
        if len(text) > 1800:
            text = text[:1800] + "..."
        if total_chars + len(text) > MAX_HISTORY_CHARS and trimmed:
            break
        sender = turn.get("sender")
        role = "user" if sender == "user" else "assistant"
        trimmed.append({"role": role, "content": text})
        total_chars += len(text)
    trimmed.reverse()
    return trimmed


def _sanitize_http_url(raw_url: str) -> str:
    link = (raw_url or "").strip()
    parsed = urlparse(link)
    if parsed.scheme in {"http", "https"} and parsed.netloc:
        return link
    return ""


def _extract_browser_search_sources(message_obj: Dict[str, Any]) -> List[Dict[str, str]]:
    """
    Safely extract verified source links returned by Groq built-in `browser_search`.
    Inspects `executed_tools` and `annotations` (`url_citation`) without fabricating URLs.
    """
    sources: List[Dict[str, str]] = []
    seen_urls = set()

    def add_source(title: str, url: str, snippet: str = ""):
        clean_url = _sanitize_http_url(url)
        if not clean_url or clean_url in seen_urls:
            return
        seen_urls.add(clean_url)
        clean_snippet = (snippet or "").replace("\n", " ").strip()
        if len(clean_snippet) > 320:
            clean_snippet = clean_snippet[:317].rstrip() + "..."
        sources.append({
            "title": (title or clean_url).strip(),
            "link": clean_url,
            "snippet": clean_snippet,
        })

    executed_tools = message_obj.get("executed_tools") or []
    if isinstance(executed_tools, list):
        for tool in executed_tools:
            if not isinstance(tool, dict):
                continue
            sr = tool.get("search_results")
            items = []
            if isinstance(sr, list):
                items = sr
            elif isinstance(sr, dict):
                items = sr.get("results") or []
            for item in items:
                if not isinstance(item, dict):
                    continue
                add_source(
                    item.get("title") or item.get("url") or "Web Source",
                    item.get("url") or item.get("link") or "",
                    item.get("snippet") or item.get("content") or "",
                )

    annotations = message_obj.get("annotations") or []
    if isinstance(annotations, list):
        for ann in annotations:
            if not isinstance(ann, dict):
                continue
            cit = ann.get("url_citation") if isinstance(ann.get("url_citation"), dict) else ann
            add_source(
                cit.get("title") or cit.get("url") or "Web Source",
                cit.get("url") or "",
                "",
            )

    return sources[:6]


_FOLLOWUP_ANAPHORA_RE = re.compile(
    r"\b(it|its|it's|they|them|their|those|these|this topic|that topic|this field|that field|"
    r"this language|that language|this framework|this role|that role|that one|previous answer|"
    r"earlier answer|above answer|previous response|last answer|above|earlier)\b",
    re.I,
)
_FOLLOWUP_OPEN_RE = re.compile(
    r"^\s*(and\b|what about\b|tell me more\b|more details\b|elaborate\b|explain (it|that|this|more|further|again|in simpler)\b|"
    r"simplify\b|in simpler\b|what are (the )?(advantages|disadvantages|benefits|drawbacks|pros and cons)\??\s*$|"
    r"which (technologies|tools|skills|languages|frameworks) (are|should|do)\b|"
    r"give (me )?(an? )?examples?\b|how long does it take\b)",
    re.I,
)


def is_followup_question(query: str) -> bool:
    """
    Determine whether the user's message genuinely depends on earlier conversation turns.
    Prevents unrelated new topics (e.g. resume, AI, Python roadmap, solar system) from
    inheriting stale context from earlier turns.
    """
    if not query or not isinstance(query, str):
        return False
    q = query.strip()
    if _FOLLOWUP_ANAPHORA_RE.search(q):
        return True
    if _FOLLOWUP_OPEN_RE.search(q):
        return True
    return False


def _clean_browser_search_citations(text: str) -> str:
    """Replace Groq internal bracket tokens like 【2†L6-L15】 with clean spacing."""
    if not text:
        return ""
    cleaned = re.sub(r"\s*【[^】]*】", "", text)
    return re.sub(r"[ \t]{2,}", " ", cleaned).strip()


def _resolve_chat_models() -> List[str]:
    preferred = (GROQ_CHAT_MODEL or os.getenv("GROQ_CHAT_MODEL", "")).strip()
    ordered: List[str] = []
    if preferred:
        ordered.append(preferred)
    for model_name in GROQ_CHAT_FALLBACK_MODELS:
        if model_name not in ordered:
            ordered.append(model_name)
    return ordered


def _generate_with_groq(
    prompt: str,
    conversation_history: Optional[List[Dict[str, Any]]] = None,
    timeout: Tuple[int, int] = (5, 25),
    max_output_tokens: int = 1300,
) -> Tuple[Optional[str], Optional[str]]:
    api_key = _get_groq_key()
    if not api_key:
        return None, "GROQ_API_KEY is not configured"

    messages: List[Dict[str, str]] = [{"role": "system", "content": SYSTEM_INSTRUCTION}]
    if conversation_history and is_followup_question(prompt):
        messages.extend(_trim_history(conversation_history))
    messages.append({"role": "user", "content": prompt})

    last_err = "Groq chat unavailable"
    for chat_model in _resolve_chat_models():
        payload = {
            "model": chat_model,
            "messages": messages,
            "temperature": 0.6,
            "max_completion_tokens": max(1, min(max_output_tokens, 6000)),
        }

        try:
            resp = requests.post(
                f"{GROQ_BASE_URL}/chat/completions",
                json=payload,
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                timeout=timeout,
            )
            if resp.status_code == 200:
                data = resp.json()
                choices = data.get("choices") or []
                if choices:
                    content = (choices[0].get("message") or {}).get("content", "")
                    if content and content.strip():
                        return content.strip(), None
                last_err = f"Empty response from Groq model {chat_model}"
                logger.warning("Groq chat returned empty content for model '%s'; trying next model.", chat_model)
                continue

            error_msg = f"Groq API ({chat_model}) returned HTTP {resp.status_code}"
            try:
                err_detail = (resp.json().get("error") or {}).get("message", "")
                if err_detail:
                    error_msg += f": {err_detail[:200]}"
            except Exception:
                pass
            last_err = error_msg
            logger.warning("Groq chat warning (%s)", error_msg)

            # Fail fast only on invalid key / auth errors (401/403); retry alternate models on 404/400/429
            if resp.status_code in (401, 403):
                return None, last_err

        except requests.exceptions.Timeout:
            logger.warning("Groq chat request timed out on model '%s'; trying next fallback.", chat_model)
            last_err = "Groq API request timed out"
        except requests.exceptions.RequestException as exc:
            logger.warning("Groq chat network error (%s); falling back.", type(exc).__name__)
            return None, "Groq API connection unavailable"
        except Exception as exc:
            logger.warning("Groq chat unexpected error (%s); falling back.", type(exc).__name__)
            return None, "Groq API error"

    return None, last_err


def generate_ai_search_response(
    prompt: str,
    conversation_history: Optional[List[Dict[str, Any]]] = None,
    timeout: Tuple[int, int] = (5, 45),
) -> Tuple[Optional[str], List[Dict[str, str]], Optional[str], Optional[str]]:
    """
    Execute live web search using Groq's built-in `browser_search` tool on verified models
    (`openai/gpt-oss-20b` or `openai/gpt-oss-120b`).
    Returns: (reply_text, sources_list, model_used, error_message)
    """
    if not is_browser_search_configured():
        return None, [], None, "Groq browser_search is not configured"

    api_key = _get_groq_key()
    messages: List[Dict[str, str]] = [{"role": "system", "content": SEARCH_SYSTEM_INSTRUCTION}]
    if conversation_history and is_followup_question(prompt):
        messages.extend(_trim_history(conversation_history))
    messages.append({"role": "user", "content": prompt})

    last_error = "Groq browser_search unavailable"
    for search_model in _resolve_browser_search_models():
        payload = {
            "model": search_model,
            "messages": messages,
            "tools": [{"type": "browser_search"}],
            "tool_choice": "required",
            "temperature": 0.6,
            "max_completion_tokens": 2000,
        }
        try:
            resp = requests.post(
                f"{GROQ_BASE_URL}/chat/completions",
                json=payload,
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                timeout=timeout,
            )
            if resp.status_code == 200:
                data = resp.json()
                choices = data.get("choices") or []
                if choices:
                    msg_obj = choices[0].get("message") or {}
                    content = _clean_browser_search_citations(msg_obj.get("content") or "")
                    sources = _extract_browser_search_sources(msg_obj)
                    if content:
                        return content, sources, search_model, None
                last_error = "Empty browser_search response"
                continue

            error_msg = f"HTTP {resp.status_code}"
            try:
                err_detail = (resp.json().get("error") or {}).get("message", "")
                if err_detail:
                    error_msg += f": {err_detail[:200]}"
            except Exception:
                pass
            last_error = f"Groq browser_search ({search_model}) failed: {error_msg}"
            logger.warning("%s", last_error)

            if resp.status_code in (401, 403):
                break
        except requests.exceptions.Timeout:
            last_error = f"Groq browser_search ({search_model}) timed out"
            logger.warning("%s", last_error)
            continue
        except requests.exceptions.RequestException as exc:
            last_error = f"Groq browser_search network error ({type(exc).__name__})"
            logger.warning("%s", last_error)
            break
        except Exception as exc:
            last_error = f"Groq browser_search unexpected error ({type(exc).__name__})"
            logger.warning("%s", last_error)
            break

    return None, [], None, last_error


def _extract_gemini_search_sources(candidate: Dict[str, Any]) -> List[Dict[str, str]]:
    metadata = candidate.get("groundingMetadata")
    chunks = metadata.get("groundingChunks", []) if isinstance(metadata, dict) else []
    sources: List[Dict[str, str]] = []
    seen_urls = set()

    for chunk in chunks:
        web = chunk.get("web") if isinstance(chunk, dict) else None
        if not isinstance(web, dict):
            continue
        url = _sanitize_http_url(web.get("uri", ""))
        if not url or url in seen_urls:
            continue
        seen_urls.add(url)
        sources.append({
            "title": (web.get("title") or url).strip(),
            "link": url,
            "snippet": "",
        })
    return sources[:6]


def _request_gemini(
    prompt: str,
    conversation_history: Optional[List[Dict[str, Any]]],
    timeout: int,
    google_search: bool,
    max_output_tokens: int = 1024,
) -> Tuple[Optional[str], List[Dict[str, str]], Optional[str]]:
    api_key = _get_gemini_key()
    if not api_key:
        return None, [], "GEMINI_API_KEY is not configured"

    endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"

    contents = []
    for turn in _trim_history(conversation_history):
        role = "user" if turn["role"] == "user" else "model"
        contents.append({"role": role, "parts": [{"text": turn["content"]}]})
    contents.append({"role": "user", "parts": [{"text": prompt}]})

    payload = {
        "contents": contents,
        "systemInstruction": {
            "parts": [{"text": SEARCH_SYSTEM_INSTRUCTION if google_search else SYSTEM_INSTRUCTION}]
        },
        "generationConfig": {"temperature": 0.7, "maxOutputTokens": max_output_tokens},
    }
    if google_search:
        payload["tools"] = [{"google_search": {}}]

    try:
        resp = requests.post(
            endpoint,
            json=payload,
            headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
            timeout=timeout,
        )
        if resp.status_code == 200:
            data = resp.json()
            candidates = data.get("candidates", [])
            if candidates:
                candidate = candidates[0]
                parts = candidate.get("content", {}).get("parts", [])
                text = "\n".join(
                    part["text"].strip()
                    for part in parts
                    if isinstance(part, dict) and isinstance(part.get("text"), str) and part["text"].strip()
                )
                if text:
                    sources = _extract_gemini_search_sources(candidate) if google_search else []
                    return text, sources, None
            return None, [], "Empty response from Gemini API"
        error_msg = f"Gemini API returned HTTP {resp.status_code}"
        try:
            detail = (resp.json().get("error") or {}).get("message", "")
            if detail:
                error_msg += f": {detail[:300]}"
        except (AttributeError, TypeError, ValueError):
            pass
        logger.warning("Gemini API request failed (%s)", error_msg)
        return None, [], error_msg
    except requests.exceptions.Timeout:
        logger.warning("Gemini API request timed out after %ds.", timeout)
        return None, [], "Request timed out"
    except requests.exceptions.RequestException as exc:
        logger.warning("Gemini API request failed (%s).", type(exc).__name__)
        return None, [], "Could not connect to Gemini API"
    except (ValueError, KeyError, TypeError) as exc:
        logger.warning("Gemini API returned an invalid response (%s).", type(exc).__name__)
        return None, [], "Gemini API returned an invalid response"


def _generate_with_gemini(
    prompt: str,
    conversation_history: Optional[List[Dict[str, Any]]] = None,
    timeout: int = 12,
    max_output_tokens: int = 1024,
) -> Tuple[Optional[str], Optional[str]]:
    reply, _, error = _request_gemini(
        prompt,
        conversation_history=conversation_history,
        timeout=timeout,
        google_search=False,
        max_output_tokens=max_output_tokens,
    )
    return reply, error


def is_gemini_google_search_configured() -> bool:
    return _get_provider() == "gemini" and is_ai_configured()


def generate_gemini_search_response(
    prompt: str,
    conversation_history: Optional[List[Dict[str, Any]]] = None,
    timeout: int = 45,
) -> Tuple[Optional[str], List[Dict[str, str]], Optional[str], Optional[str]]:
    """Generate an answer grounded with Google Search and return its cited sources."""
    if not is_gemini_google_search_configured():
        return None, [], None, "Gemini Google Search grounding is not configured"
    reply, sources, error = _request_gemini(
        prompt,
        conversation_history=conversation_history,
        timeout=timeout,
        google_search=True,
    )
    return reply, sources, GEMINI_MODEL, error


def generate_ai_response(
    prompt: str,
    conversation_history: Optional[List[Dict[str, Any]]] = None,
    timeout: int = 18,
    max_output_tokens: Optional[int] = None,
) -> Tuple[Optional[str], Optional[str]]:
    """
    Generate an AI reply using the configured provider.
    Returns (reply_text, error_message). On unconfigured or failure, returns (None, reason)
    so the caller seamlessly falls back to the local knowledge engine.
    """
    if not is_ai_configured():
        return None, "AI is not enabled or API key is not configured"

    provider = _get_provider()
    if provider == "groq":
        return _generate_with_groq(
            prompt,
            conversation_history=conversation_history,
            timeout=(5, timeout),
            max_output_tokens=max_output_tokens or 1300,
        )
    if provider == "gemini":
        return _generate_with_gemini(
            prompt,
            conversation_history=conversation_history,
            timeout=timeout,
            max_output_tokens=max_output_tokens or 1024,
        )
    return None, f"Unsupported AI provider: {provider}"


def normalize_technical_transcript(text: str) -> str:
    """
    Apply safe formatting and casing normalization for technical terms in transcribed speech.
    Never blindly replaces unrelated English words without clear formatting evidence.
    """
    if not text or not isinstance(text, str):
        return ""

    s = text.strip()

    # Exact phonetic / spacing formatting fixes for programming names
    s = re.sub(r"\b(?:post\s*gres?\s*sql|post\s*gre\s*sql|postgres\s+sql)\b", "PostgreSQL", s, flags=re.I)
    s = re.sub(r"\bjava\s+scripts?\b", "JavaScript", s, flags=re.I)
    s = re.sub(r"\btype\s+scripts?\b", "TypeScript", s, flags=re.I)
    s = re.sub(r"\breact\s+js\b|\breactjs\b", "React", s, flags=re.I)
    s = re.sub(r"\bnode\s+js\b|\bnode\s+dot\s+js\b", "Node.js", s, flags=re.I)
    s = re.sub(r"\bfast\s+a\s+p\s+i\b|\bfastapi\b", "FastAPI", s, flags=re.I)
    s = re.sub(r"\brest\s+a\s+p\s+i\b", "REST API", s, flags=re.I)
    s = re.sub(r"\ba\s+p\s+is\b", "APIs", s, flags=re.I)
    s = re.sub(r"\ba\s+p\s+i\b", "API", s, flags=re.I)
    s = re.sub(r"\bh\s+t\s+m\s+l\b", "HTML", s, flags=re.I)
    s = re.sub(r"\bc\s+s\s+s\b", "CSS", s, flags=re.I)
    s = re.sub(r"\bd\s+jango\b", "Django", s, flags=re.I)
    s = re.sub(r"\bdata\s+bases?\b", "database", s, flags=re.I)
    s = re.sub(r"\broad\s+maps?\b", "roadmap", s, flags=re.I)
    s = re.sub(r"\bfull[- ]stack\b", "full stack", s, flags=re.I)

    # Clear tech-context compound spacing (back end / front end)
    s = re.sub(
        r"\bback[- ]end(?=\s+(?:developer|development|engineer|engineering|roadmap|web|api|code|server|skills?|framework|stack|interview|questions?)\b)",
        "backend",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"(\b(?:python|flask|django|node\.js|fastapi|server|api|frontend)\s+(?:and\s+)?)back[- ]end\b",
        r"\1backend",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"\bfront[- ]end(?=\s+(?:developer|development|engineer|engineering|roadmap|web|ui|ux|skills?|framework|stack|interview|questions?)\b)",
        "frontend",
        s,
        flags=re.I,
    )
    s = re.sub(
        r"(\b(?:html|css|javascript|react|backend)\s+(?:and\s+)?)front[- ]end\b",
        r"\1frontend",
        s,
        flags=re.I,
    )

    # Standardize casing only for already-recognized technical nouns
    s = re.sub(r"\bpython\b", "Python", s, flags=re.I)
    s = re.sub(r"\bflask\b", "Flask", s, flags=re.I)
    s = re.sub(r"\bdjango\b", "Django", s, flags=re.I)
    s = re.sub(r"\bpostgresql\b", "PostgreSQL", s, flags=re.I)
    s = re.sub(r"\bjavascript\b", "JavaScript", s, flags=re.I)

    return re.sub(r"\s+", " ", s).strip()


def _resolve_whisper_models() -> List[str]:
    preferred = (GROQ_WHISPER_MODEL or os.getenv("GROQ_WHISPER_MODEL", "")).strip()
    ordered: List[str] = []
    if preferred:
        ordered.append(preferred)
    for model_name in GROQ_WHISPER_MODELS:
        if model_name not in ordered:
            ordered.append(model_name)
    return ordered


def transcribe_audio(
    file_bytes: bytes,
    filename: str = "recording.webm",
    content_type: str = "audio/webm",
    language: str = "en",
    timeout: Tuple[int, int] = (5, 25),
) -> Tuple[Optional[Dict[str, Any]], Optional[str], int]:
    """
    Transcribe recorded audio bytes using Groq Whisper (whisper-large-v3-turbo with
    whisper-large-v3 fallback if primary model is unavailable).
    Returns (result_dict, error_message, http_status).
    """
    api_key = _get_groq_key()
    if not api_key:
        return None, "Groq API key is not configured for server-side speech transcription.", 503

    if not file_bytes:
        return None, "Audio payload is empty.", 400

    last_err = "Speech transcription unavailable."
    last_status = 502

    for whisper_model in _resolve_whisper_models():
        try:
            resp = requests.post(
                f"{GROQ_BASE_URL}/audio/transcriptions",
                headers={"Authorization": f"Bearer {api_key}"},
                files={"file": (filename, file_bytes, content_type)},
                data={
                    "model": whisper_model,
                    "language": language or "en",
                    "prompt": WHISPER_TECH_PROMPT,
                    "temperature": "0",
                    "response_format": "verbose_json",
                },
                timeout=timeout,
            )

            if resp.status_code == 200:
                data = resp.json()
                raw_text = (data.get("text") or "").strip()

                segments = data.get("segments") or []
                if raw_text and segments:
                    avg_no_speech = sum(float(seg.get("no_speech_prob", 0.0)) for seg in segments) / len(segments)
                    if avg_no_speech > 0.85 and raw_text.lower().strip() in _HALLUCINATION_SILENCE_PHRASES:
                        raw_text = ""

                cleaned_text = normalize_technical_transcript(raw_text) if raw_text else ""
                return {
                    "text": cleaned_text,
                    "raw_text": raw_text,
                    "model": whisper_model,
                    "provider": "groq",
                    "language": data.get("language", language or "en"),
                    "duration": data.get("duration"),
                }, None, 200

            error_msg = f"Groq Whisper ({whisper_model}) returned HTTP {resp.status_code}"
            try:
                err_detail = (resp.json().get("error") or {}).get("message", "")
                if err_detail:
                    error_msg += f": {err_detail[:200]}"
            except Exception:
                pass
            logger.warning("Groq Whisper transcription warning: %s", error_msg)
            last_err = error_msg
            last_status = 429 if resp.status_code == 429 else (401 if resp.status_code == 401 else 502)

            # Retry alternate Whisper model only if current model wasn't accepted (400/404)
            if resp.status_code not in (400, 404):
                return None, last_err, last_status

        except requests.exceptions.Timeout:
            logger.warning("Groq Whisper transcription timed out.")
            return None, "Speech transcription timed out. Please try again or type your message.", 504
        except requests.exceptions.RequestException as exc:
            logger.warning("Groq Whisper network failure: %s", type(exc).__name__)
            return None, "Could not reach speech transcription service.", 503
        except Exception as exc:
            logger.warning("Groq Whisper unexpected failure: %s", type(exc).__name__)
            return None, "Speech transcription failed unexpectedly.", 500

    return None, last_err, last_status
