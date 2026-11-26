@echo off
echo ========================================================
echo Launching AI Debt Relief & Financial Recovery Platform
echo ========================================================
echo Starting Backend API Server (Port 8000)...
start "AI Debt Relief - Backend API" cmd /k "cd /d %~dp0backend && if exist .venv\Scripts\activate.bat (call .venv\Scripts\activate.bat) && python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload"

echo Starting Frontend Web Client (Port 5173)...
start "AI Debt Relief - Frontend UI" cmd /k "cd /d %~dp0frontend && npm run dev"

echo.
echo Both servers are launching in separate windows!
echo - Frontend UI: http://localhost:5173
echo - Swagger API Docs: http://127.0.0.1:8000/docs
echo.
pause
