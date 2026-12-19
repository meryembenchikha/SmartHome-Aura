@echo off
cd /d "%~dp0"
echo Attention : cette operation supprime la base de donnees et l'historique.
choice /M "Confirmer la reinitialisation"
if errorlevel 2 exit /b 0
if exist backend\instance\smarthome.db del backend\instance\smarthome.db
echo Base reinitialisee. Relancez start.bat pour la recreer.
pause
