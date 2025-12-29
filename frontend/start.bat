@echo off
echo ================================
echo Aerial Classification System
echo ================================
echo.

REM Start Python Backend Server
echo [1/2] Starting Python Backend Server...
cd ..\backend
start cmd /k "..\.venv\Scripts\activate && python server.py"
timeout /t 3 /nobreak >nul

REM Start Electron Frontend
echo [2/2] Starting Electron Frontend...
cd ..\frontend
npm start

pause