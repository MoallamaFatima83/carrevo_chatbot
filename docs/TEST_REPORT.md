# Carrevo Comprehensive Testing & Stability Report

**Project**: Carrevo — Career, Course & Skill Guidance Platform  
**Target Directory**: `C:\Users\LENOVO\Downloads\carrevo_website-3`  
**Date of Testing**: December 13, 2026  
**Operating System**: Windows 11 (PowerShell / Command Prompt)  
**Database**: PostgreSQL 18 (`localhost:5432`, database `carrevo`)  
**Python Environment**: Python 3.14.2 (`backend\venv`, Waitress 3.0.2 WSGI server)

---

## 1. Automated Verification Summary (`tests/`)

All 29 automated tests across 3 test suites passed (`pytest tests -v`):

- `tests/test_carrevo_complete.py`: **16 / 16 PASSED**
- `tests/test_auth_postgres.py`: **2 / 2 PASSED**
- `tests/test_groq_voice_stability.py`: **11 / 11 PASSED**
- **Frontend JavaScript Syntax (`node --check`)**: `frontend/js/auth.js`, `frontend/js/script.js`, `frontend/js/quiz.js` — **PASSED**

---

## 2. Live Groq API & Real-World Verification

| Area | Verification Method | Status | Notes |
| :--- | :--- | :---: | :--- |
| **Real Groq Chat (`openai/gpt-oss-120b`)** | Live `POST /api/chat` against Groq cloud using `.env` `GROQ_API_KEY` | **PASS** | Answered frontend, resume, AI, Python roadmap, variable, and solar system prompts cleanly; multi-model fallback (`429`/`404`) switches to alternate Groq models (`openai/gpt-oss-20b`, `qwen/qwen3.8-27b`). |
| **Topic Isolation vs. Follow-Ups** | Live Groq multi-turn + `test_09` | **PASS** | `"What are its advantages?"` and `"Which technologies are used?"` retained frontend context; `"How do I create a professional resume?"`, `"Explain artificial intelligence."`, `"Create a learning roadmap for Python."`, and `"What is the solar system?"` answered independently without frontend bias. |
| **Groq Live `browser_search` (`openai/gpt-oss-20b`)** | Live `POST /api/chat` on latest Python & AI news | **PASS** | `"What is the latest version of Python?"` (5 real URLs, returned Python 3.15.3) and `"What are the latest developments in AI?"` (6 real URLs) used `browser_search`; `"Explain what a variable is."` routed to ordinary chat without search. |
| **Groq Whisper Speech-to-Text (`whisper-large-v3`)** | Live `POST /api/speech/transcribe` with Windows TTS-synthesized `.wav` | **PASS** | Uploaded real `.wav` audio (`"Python Flask backend developer"`) and received accurate transcription `Python, Flask, backend, developer.` (HTTP 200). |
| **Physical Microphone Capture** | Hardware audio capture in Chrome | **NOT TESTED** | Automated environment has no physical microphone hardware; requires manual live microphone test in Chrome. |
| **Browser UI Workflows (`http://127.0.0.1:5000`)** | Live Chromium browser | **PASS** | Verified registration, dark theme CSS/JS asset loading (`200`), `Groq AI + Web` badge, topic switching, `Groq Web Search` + 5 clickable `Verified Sources`, TTS `Listen`/`Pause`/`Resume`/`Stop`, 1-card 5/5 Skills Quiz, reload persistence, and logout with 0 JS console errors. *(Subsequent targeted scroll/table fix in `script.js` passed `node --check`; visual re-check skipped due to browser subagent 503 unavailability).* |
| **Startup & Stop Scripts** | `START_CARREVO.bat` & `STOP_CARREVO.bat` | **PASS** | Waitress serves cleanly on `127.0.0.1:5000`, health-check loop succeeds, duplicate guard works cleanly. |
| **PostgreSQL Preservation** | Direct DB count check | **PASS** | Preserved all 4 existing users, 21 conversations, 218 messages, and 7 roadmap progress records. |
