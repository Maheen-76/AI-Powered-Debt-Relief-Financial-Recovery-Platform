@echo off
echo ========================================================
echo Running AI Debt Relief Platform - Pytest Verification
echo ========================================================
cd /d "%~dp0backend"
if exist ".venv\Scripts\activate.bat" (
    call ".venv\Scripts\activate.bat"
)
python -m pytest tests/ -v
pause
