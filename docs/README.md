# Carrevo — AI & Local Career, Course & Skill Guidance Platform

Carrevo is a complete career and skill guidance conversational website designed for students, beginners, job seekers, and career changers. It provides personalized career matching, step-by-step learning roadmaps with progress tracking, beginner-to-advanced course tutorials with working code examples, resume guidance, interview preparation, and voice support.

---

## 🌟 Key Features

1. **Dual-Mode Chatbot Architecture**:
   - **Mode A (Zero API Keys Required)**: Works 100% locally out of the box using a local educational Knowledge Engine, intent classifier, skill extractor, and career matching algorithm.
   - **Mode B (Optional AI Integration)**: Seamlessly integrates with Google Gemini (`gemini-2.5-flash`) when configured in `.env`, automatically falling back to the local engine if the API is unavailable.
2. **Comprehensive Course Knowledge System**:
   - Covers 12 educational categories: Programming Languages (Python, Java, C, C++, JavaScript, TypeScript), Web Development (HTML5, CSS3, React, Node.js), Databases (SQL, PostgreSQL), Computer Science & IT (DSA, Cybersecurity), AI & Emerging Tech (Machine Learning, Generative AI), Data & Analytics, UI/UX Design, Soft Skills, and more.
   - Includes beginner, intermediate, and advanced topics, syntax patterns, working code examples, exercises, and interview questions.
3. **Interactive Learning Roadmaps & Progress Tracking**:
   - Step-by-step milestone roadmaps for target careers.
   - Users can update step progress (`Not Started`, `In Progress`, `Completed`), which is saved permanently in PostgreSQL.
4. **Professional, Modern User Interface**:
   - Clean navy and violet theme comfortable for long study sessions.
   - Modern login and registration pages with password visibility toggles and form validation.
   - Collapsible sidebar with New Chat, Quick Tools, chat history, and user profile logout.
   - Bot messages support Markdown rendering, formatted code blocks with "Copy Code" buttons, and "Copy Response" buttons.
5. **Voice Input & Spoken Output**:
   - Speech-to-Text with animated microphone recording indicator.
   - Text-to-Speech toggle with mute/unmute control.
6. **Robust Authentication & Security**:
   - Secure password hashing with scrypt.
   - User-scoped chat history in PostgreSQL with token-based session revocation on logout.

---

## 🚀 How to Run Carrevo on Windows

### Normal Daily Usage (One Click)
1. Double-click **`START_CARREVO.bat`** in the project root.
2. Your web browser will automatically open **`http://127.0.0.1:5000`**.
3. Log in or create an account to start chatting with Carrevo.
4. When finished, double-click **`STOP_CARREVO.bat`** to safely stop the server.

---

## ⚙️ Initial Setup (If moving to a new laptop or fresh install)

1. Ensure **PostgreSQL** is installed and the service is running.
2. Double-click **`SETUP_CARREVO.bat`**.
   - Verifies Python 3 and PostgreSQL connectivity.
   - Sets up the virtual environment (`backend\venv`).
   - Verifies all dependencies.
   - Initializes database tables safely without modifying existing records.

---

## 🔑 How to Use Without an API Key vs. Adding an API Key

### Mode A: Without an API Key (Default)
Carrevo starts in **Local Mode** automatically. You do **not** need any API key to use Carrevo. All courses, roadmaps, career recommendations, quizzes, chat history, and voice features function locally.

### Mode B: Enabling Groq AI, Built-in Browser Search & Whisper Voice
You only need **ONE** Groq API key for text chat, live internet search, and Whisper voice-to-text:
1. Open `backend/.env` in any text editor.
2. Add your single `GROQ_API_KEY`:
   ```env
   AI_PROVIDER=groq
   AI_ENABLED=true
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_CHAT_MODEL=llama-3.3-70b-versatile
   GROQ_SEARCH_MODEL=openai/gpt-oss-20b
   GROQ_WHISPER_MODEL=whisper-large-v3-turbo
   ```
3. Save the file and restart Carrevo via `START_CARREVO.bat`.
4. The sidebar badge updates automatically (`Groq AI + Web`). If `GROQ_API_KEY` is missing, invalid, or hits a quota limit, Carrevo automatically falls back to Local Mode without crashing and clearly notes when answers are not verified live.

---

## 🧪 Running Automated Tests

To run all automated test suites at any time from the project root in PowerShell or Command Prompt:

```powershell
.\backend\venv\Scripts\python.exe -m pytest tests -v
```

The test suites in `tests/` verify database connections, authentication & refresh tokens, chat history scoping, topic isolation vs. follow-ups, Groq chat & `browser_search`, Groq Whisper validation, sidebar conversations, skills quiz, and organized static asset serving. See `docs/TEST_REPORT.md` for full test logs.

---

## 📂 Project Structure

```
carrevo_website-3/
├── SETUP_CARREVO.bat             # One-click Windows environment setup
├── START_CARREVO.bat             # One-click launcher (starts Waitress & opens browser)
├── STOP_CARREVO.bat              # Safe process stopper
├── .gitignore                    # Git ignore rules (protects .env and secrets)
├── backup_pre_upgrade/           # Original pre-upgrade backup
├── docs/
│   ├── README.md                 # Project documentation
│   └── TEST_REPORT.md            # Comprehensive testing report
├── tests/
│   ├── test_carrevo_complete.py  # Platform & knowledge engine tests
│   ├── test_auth_postgres.py     # PostgreSQL auth integration tests
│   └── test_groq_voice_stability.py # Groq AI, browser_search, voice & topic isolation tests
├── backend/
│   ├── app.py                    # Flask application, Waitress WSGI & API routes
│   ├── ai_engine.py              # Unified Groq AI (chat, browser_search, Whisper STT)
│   ├── web_search.py             # Live web search routing (Groq browser_search)
│   ├── auth.py                   # Password hashing (scrypt) & JWT access/refresh tokens
│   ├── db.py                     # PostgreSQL connection & query helpers
│   ├── init_db.py                # Safe database table initialization script
│   ├── database.sql              # SQL schema & initial career paths
│   ├── requirements.txt          # Python dependencies
│   ├── .env                      # Private configuration (DB password, JWT secret, GROQ_API_KEY)
│   ├── .env.example              # Environment configuration template
│   └── knowledge/                # Local Educational & Career Knowledge Base
└── frontend/
    ├── index.html                # Main chatbot interface
    ├── login.html                # Login page
    ├── register.html             # Registration page
    ├── css/
    │   └── style.css             # Navy/violet design system
    └── js/
        ├── auth.js               # Shared auth, refresh & API fetch helpers
        ├── script.js             # Chat controller, roadmaps, MediaRecorder & SpeechSynthesis
        └── quiz.js               # Interactive MCQ quiz module
```
