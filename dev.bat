@echo off
set PYTHONDONTWRITEBYTECODE=1
call "%~dp0venv\Scripts\activate.bat"
python -m uvicorn main:app --reload
pause