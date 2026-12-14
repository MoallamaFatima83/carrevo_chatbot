@echo off
title Carrevo - Stop Server

echo ======================================================================
echo                         STOPPING CARREVO
echo ======================================================================
echo.

:: Find PID listening on port 5000 and store in a temp file
set "TMPFILE=%TEMP%\carrevo_pid.tmp"
netstat -ano | findstr :5000 | findstr /i LISTENING > "%TMPFILE%" 2>nul

set "FOUND=0"

:: Read each matching line
for /f "tokens=5" %%P in ('type "%TMPFILE%"') do (
    echo Found Carrevo process on port 5000  [PID: %%P]
    taskkill /F /PID %%P >nul 2>&1
    if not errorlevel 1 (
        echo   Process %%P terminated safely.
        set "FOUND=1"
    ) else (
        echo   Could not terminate process %%P  - it may have already exited.
    )
)

del /q "%TMPFILE%" 2>nul

if "%FOUND%"=="1" (
    echo.
    echo Port 5000 is now released.  Carrevo has been stopped successfully.
) else (
    echo No active Carrevo process found on port 5000.  It may already be stopped.
)

echo.
timeout /t 3 /nobreak >nul 2>&1 || ping 127.0.0.1 -n 3 >nul 2>&1
