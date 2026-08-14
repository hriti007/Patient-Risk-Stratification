@echo off
echo Starting NeuroRisk AI Dashboard...
echo.

REM Start backend
echo Starting Flask backend...
cd backend
call venv\Scripts\activate
start cmd /k "python app.py"

REM Wait a bit
timeout /t 3 /nobreak > nul

REM Start frontend
echo Starting React frontend...
cd ..\frontend
start cmd /k "npm run dev"

echo.
echo Application started!
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:5173
echo.
echo Press any key to close this window...
pause > nul
