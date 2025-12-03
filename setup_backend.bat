@echo off
REM Backend setup script for Windows

echo Setting up Math Animation Platform Backend...

REM Create virtual environment
python -m venv venv
call venv\Scripts\activate.bat

REM Install dependencies
pip install --upgrade pip
pip install -r backend\requirements.txt

echo Backend setup complete!
echo To activate: venv\Scripts\activate.bat
echo To run: cd backend ^&^& python main.py

pause

