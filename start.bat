@echo off
echo Activating Virtual Environment...
call venv\Scripts\activate.bat

echo Starting FastAPI Backend...
python -m uvicorn app.main:app --reload

pause
