"""
Live Internet Search coordination for Carrevo.

Uses Groq's official built-in `browser_search` tool (with the single GROQ_API_KEY
on supported models like `openai/gpt-oss-20b` and `openai/gpt-oss-120b`) — no Tavily key required.
Optionally supports legacy Google Custom Search if GOOGLE_API_KEY + GOOGLE_CSE_ID are manually set.
"""

import logging
import os
import re
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv

import ai_engine

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"), override=False)

logger = logging.getLogger("carrevo.web_search")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "").strip()
GOOGLE_CSE_ID = os.getenv("GOOGLE_CSE_ID", "").strip()
GOOGLE_SEARCH_URL = "https://www.googleapis.com/customsearch/v1"

_LIVE_SEARCH_PATTERNS = re.compile(
    r"\b(latest|newest|current|recent|today|now|2025|2026|2027|release|version|"
    r"news|trend|trends|research on|latest research|recent papers|academic papers|"
    r"benchmark|market demand|search for|look up|search the web)\b",
    re.I,
)
_FOLLOWUP_ONLY_PATTERNS = re.compile(
    r"\b(previous answer|earlier answer|above answer|simpler language|simplify that|explain that again)\b",
    re.I,
)


def _get_google_creds() -> Tuple[str, str]:
    key = (GOOGLE_API_KEY or os.getenv("GOOGLE_API_KEY", "")).strip()
    cx = (GOOGLE_CSE_ID or os.getenv("GOOGLE_CSE_ID", "")).strip()
    return key, cx


def is_google_configured() -> bool:
    key, cx = _get_google_creds()
    return bool(key and cx)


def is_configured() -> bool:
    return (
        ai_engine.is_gemini_google_search_configured()
        or ai_engine.is_browser_search_configured()
        or is_google_configured()
    )


def get_search_status() -> Dict[str, object]:
    if ai_engine.is_gemini_google_search_configured():
        return {"search_configured": True, "provider": "gemini_google_search"}
    if ai_engine.is_browser_search_configured():
        return {"search_configured": True, "provider": "groq_browser_search"}
    if is_google_configured():
        return {"search_configured": True, "provider": "google"}
    return {"search_configured": False, "provider": "none"}


def needs_live_search(query: str, intent: Optional[str] = None, research_intents: Optional[set] = None) -> bool:
    """Decide whether a user query requires live internet verification."""
    if not query or not isinstance(query, str):
        return False
    q = query.strip()
    if len(q) < 4 or _FOLLOWUP_ONLY_PATTERNS.search(q):
        return False
    if intent == "research_local":
        return True
    if _LIVE_SEARCH_PATTERNS.search(q):
        return True
    if research_intents and intent in research_intents and intent == "fallback":
        # Open-ended fallback questions that look factual/timely
        return bool(re.search(r"\b(who|when|what happened|price|salary in 202|job market)\b", q, re.I))
    return False


def _sanitize_url(raw_url: str) -> str:
    link = (raw_url or "").strip()
    parsed = urlparse(link)
    if parsed.scheme in {"http", "https"} and parsed.netloc:
        return link
    return ""


def web_search(query: str, num: int = 4) -> List[Dict[str, str]]:
    """Optional Google Custom Search fallback if GOOGLE_API_KEY + GOOGLE_CSE_ID are manually configured."""
    key, cx = _get_google_creds()
    if not (key and cx):
        return []
    try:
        num = min(max(int(num), 1), 10)
    except (TypeError, ValueError):
        return []
    try:
        resp = requests.get(
            GOOGLE_SEARCH_URL,
            params={"key": key, "cx": cx, "q": query, "num": num},
            timeout=8,
        )
        resp.raise_for_status()
        data = resp.json()
    except (requests.RequestException, ValueError):
        return []
    if not isinstance(data, dict):
        return []

    results: List[Dict[str, str]] = []
    for item in (data.get("items") or [])[:num]:
        if not isinstance(item, dict):
            continue
        link = _sanitize_url(item.get("link", ""))
        if not link:
            continue
        results.append({
            "title": (item.get("title") or link).strip(),
            "link": link,
            "snippet": (item.get("snippet") or "").replace("\n", " ").strip(),
        })
    return results


def build_research_answer(query: str, results: list) -> str:
    """Compose a short, source-numbered answer from search snippets."""
    if not results:
        return (
            "Live internet search is currently unavailable, so this response uses Carrevo's local knowledge "
            "and has not been verified against live web sources."
        )
    lines = [f'Here\'s what I found researching "{query}":', ""]
    for i, r in enumerate(results, 1):
        if not isinstance(r, dict):
            continue
        title = (r.get("title") or r.get("link") or "Source").strip()
        snippet = (r.get("snippet") or "").replace("\n", " ").strip()
        lines.append(f"{i}. {title} — {snippet} [{i}]")
    if len(lines) == 2:
        return (
            "Live internet search returned no verifiable web results, so this response is not verified live."
        )
    return "\n".join(lines)
