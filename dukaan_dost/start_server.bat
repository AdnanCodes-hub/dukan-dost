@echo off
title Dukaan Dost Server
cd /d "%~dp0"
echo Starting Dukaan Dost on http://127.0.0.1:8000
.venv\Scripts\python.exe -m uvicorn server:app --host 0.0.0.0 --port 8000
pause
