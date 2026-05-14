@echo off
REM SynapseSafe - Run Both Desktop Guardian and Web Server
REM This batch file starts both components in separate windows

setlocal enabledelayedexpansion

REM Define paths
set DESKTOP_GUARDIAN_PATH=C:\Users\Asus\Downloads\Synapsesafe\Synapsesafe\synapse\synapse\desktop_guardian_prototype
set WEB_SERVER_PATH=C:\Users\Asus\Downloads\Synapsesafe\Synapsesafe\synapsesafe-final (3)\synapsesafe-final

REM Start Web Server in new window
echo Starting SynapseSafe Web Server...
start "SynapseSafe Web Server" cmd /k "cd /d "!WEB_SERVER_PATH!" && echo Installing dependencies... && npm install >nul 2>&1 && echo Starting server on http://localhost:3000 && node server.js"

REM Wait 3 seconds for web server to start
timeout /t 3 /nobreak

REM Start Desktop Guardian in new window
echo Starting Desktop Guardian...
start "Desktop Guardian" cmd /k "cd /d "!DESKTOP_GUARDIAN_PATH!" && echo Checking Python dependencies... && pip install -q -r requirements.txt 2>nul && echo Starting Desktop Guardian Prototype && python main.py"

REM Inform user
echo.
echo ==============================================
echo SynapseSafe is Starting!
echo ==============================================
echo Web Server: http://localhost:3000
echo Videos Page: http://localhost:3000/videos
echo.
echo Both windows will remain open while running.
echo Close any window to stop that component.
echo ==============================================
echo.
