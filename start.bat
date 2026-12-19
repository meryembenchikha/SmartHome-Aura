@echo off
setlocal
title SmartHome-Aura
cd /d "%~dp0"
if not exist "backend\venv\Scripts\python.exe" (
 echo Lancez d'abord install.bat
 pause
 exit /b 1
)
echo Demarrage de SmartHome-Aura...
start "SmartHome-Aura Backend" /min cmd /c "cd /d ""%~dp0backend"" && ""%~dp0backend\venv\Scripts\python.exe"" run.py"
timeout /t 3 /nobreak >nul
start "" http://127.0.0.1:5000
echo.
echo Application : http://127.0.0.1:5000
echo Pour arreter, lancez stop.bat.
pause
