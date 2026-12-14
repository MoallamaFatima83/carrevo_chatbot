
@echo off
setlocal
title Carrevo - Server

echo ======================================================================
echo                         STARTING CARREVO
echo ======================================================================
echo.

set "PROJECT_DIR=%~dp0"
set "BACKEND_DIR=%PROJECT_DIR%backend"
set "VENV_PY=%BACKEND_DIR%\venv\Scripts\python.exe"
set "LOG_FILE=%BACKEND_DIR%\startup_error.txt"
set "HEALTH_URL=http://127.0.0.1:5000/api/health"

if not exist "%VENV_PY%" (
    echo [ERROR] Virtual environment not found:
    echo %VENV_PY%
    pause
    exit /b 1
)

REM Check whether Carrevo is already responding
curl --silent --fail "%HEALTH_URL%" >nul 2>&1
if not errorlevel 1 (
    echo [Notice] Carrevo is already running.
    start "" "http://127.0.0.1:5000"
    goto :running_banner
)

REM Start backend
echo [1/3] Starting Carrevo backend service...
type nul > "%LOG_FILE%" 2>nul

start "Carrevo Server" /d "%BACKEND_DIR%" /min cmd /c ""%VENV_PY%" app.py > "%LOG_FILE%" 2>&1"

REM Wait up to 60 seconds for API health
echo [2/3] Waiting for Carrevo backend to become ready...
set "ATTEMPTS=0"

:check_loop
timeout /t 1 /nobreak >nul 2>&1 || ping 127.0.0.1 -n 2 >nul 2>&1
set /a ATTEMPTS+=1

curl --silent --fail "%HEALTH_URL%" >nul 2>&1
if not errorlevel 1 goto :launch_browser

if %ATTEMPTS% GEQ 60 goto :startup_failed
goto :check_loop

:startup_failed
echo.
echo [ERROR] Carrevo did not respond within 60 seconds.
echo.
echo Latest startup log:
echo ----------------------------------------------------------------------
if exist "%LOG_FILE%" type "%LOG_FILE%"
echo ----------------------------------------------------------------------
echo.
pause
exit /b 1

:launch_browser
echo [3/3] Carrevo backend is ready! Opening website...
start "" "http://127.0.0.1:5000"

:running_banner
echo.
echo ======================================================================
echo             CARREVO IS RUNNING AT http://127.0.0.1:5000
echo ======================================================================
echo.
echo Use the website in your browser.
echo To stop Carrevo, double-click STOP_CARREVO.bat.
echo.
endlocal
exit /b 0
