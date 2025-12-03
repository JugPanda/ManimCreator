@echo off
REM Frontend setup script for Windows

echo Setting up Math Animation Platform Frontend...

cd frontend

REM Install dependencies
call npm install

echo Frontend setup complete!
echo To run: cd frontend ^&^& npm run dev

pause

