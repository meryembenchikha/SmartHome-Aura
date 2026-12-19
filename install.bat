@echo off
setlocal
title SmartHome-Aura - Installation
cd /d "%~dp0"
echo ==========================================
echo       SMART HOME AURA - INSTALLATION
echo ==========================================
where python >nul 2>nul
if errorlevel 1 (
 echo ERREUR : Python 3.11+ est requis. Installez Python depuis https://www.python.org/downloads/
 echo Cochez "Add Python to PATH" pendant l'installation.
 pause
 exit /b 1
)
python -c "import sys; print('Python',sys.version)"
if not exist "backend\venv\Scripts\python.exe" (
 echo Creation de l'environnement Python...
 python -m venv backend\venv
 if errorlevel 1 goto error
)
echo Installation des dependances...
backend\venv\Scripts\python.exe -m pip install --upgrade pip
backend\venv\Scripts\python.exe -m pip install -r backend\requirements.txt
if errorlevel 1 goto error
echo.
echo Installation terminee.
echo Lancez maintenant start.bat
pause
exit /b 0
:error
echo Une erreur est survenue pendant l'installation.
pause
exit /b 1
