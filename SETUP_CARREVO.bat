@echo off
setlocal enabledelayedexpansion
title Carrevo - Environment Setup

echo ======================================================================
echo              CARREVO - ONE-CLICK ENVIRONMENT SETUP
echo ======================================================================
echo.

cd /d "%~dp0"

:: 1. Locate Python 3
echo [1/5] Checking Python 3 installation...
set "PY_CMD="

if exist "%~dp0backend\venv\Scripts\python.exe" (
    set "PY_CMD=%~dp0backend\venv\Scripts\python.exe"
    echo   Found existing virtual environment Python: !PY_CMD!
    goto :check_python_version
)

py -3 --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    set "PY_CMD=py -3"
    echo   Found Python launcher: py -3
    goto :check_python_version
)

python --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    for /f "tokens=2" %%i in ('python --version 2^>^&1') do set "SYS_VER=%%i"
    if "!SYS_VER:~0,1!"=="3" (
        set "PY_CMD=python"
        echo   Found Python 3: !SYS_VER!
        goto :check_python_version
    )
)

echo [ERROR] Python 3 is required but was not found.
echo Please install Python 3.10+ from https://www.python.org/downloads/
echo Make sure to check "Add Python to PATH" during installation.
pause
exit /b 1

:check_python_version
echo   Using: %PY_CMD%

:: 2. Check PostgreSQL Service
echo.
echo [2/5] Checking PostgreSQL service...
sc query postgresql-x64-18 | findstr /i "RUNNING" >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    sc query postgresql | findstr /i "RUNNING" >nul 2>&1
    if %ERRORLEVEL% NEQ 0 (
        echo   [Notice] Attempting to start PostgreSQL service...
        net start postgresql-x64-18 >nul 2>&1
        if %ERRORLEVEL% NEQ 0 (
            net start postgresql >nul 2>&1
        )
    )
)
echo   PostgreSQL service checked.

:: 3. Setup Virtual Environment
echo.
echo [3/5] Setting up virtual environment...
if not exist "%~dp0backend\venv\Scripts\python.exe" (
    echo   Creating virtual environment in backend\venv...
    %PY_CMD% -m venv "%~dp0backend\venv"
    if %ERRORLEVEL% NEQ 0 (
        echo [ERROR] Failed to create virtual environment.
        pause
        exit /b 1
    )
)
set "VENV_PY=%~dp0backend\venv\Scripts\python.exe"
echo   Virtual environment ready: %VENV_PY%

:: 4. Verify & Install Dependencies
echo.
echo [4/5] Checking required Python dependencies...
"%VENV_PY%" -c "import flask, psycopg2, sklearn, spacy, nltk, jwt, requests, waitress" >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo   Installing required packages from backend\requirements.txt...
    "%VENV_PY%" -m pip install -r "%~dp0backend\requirements.txt"
    echo   Downloading NLP datasets if needed...
    "%VENV_PY%" -m nltk.downloader punkt punkt_tab stopwords wordnet omw-1.4 >nul 2>&1
    "%VENV_PY%" -m spacy download en_core_web_sm >nul 2>&1
) else (
    echo   All core dependencies already installed.
)

:: 5. Initialize Database & Config
echo.
echo [5/5] Checking configuration and database tables...
if not exist "%~dp0backend\.env" (
    if exist "%~dp0backend\.env.example" (
        echo   Creating backend\.env from template...
        copy "%~dp0backend\.env.example" "%~dp0backend\.env" >nul
    )
)

"%VENV_PY%" "%~dp0backend\init_db.py"
if %ERRORLEVEL% NEQ 0 (
    echo   [Warning] Database initialization encountered an issue.
    echo   Please verify your DB_PASSWORD in backend\.env matches PostgreSQL.
) else (
    echo   Database schema and tables ready.
)

echo.
echo ======================================================================
echo                     SETUP COMPLETED SUCCESSFULLY!
echo ======================================================================
echo You can now double-click "START_CARREVO.bat" to start the platform.
echo.
pause
