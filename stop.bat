@echo off
echo Arret du serveur SmartHome-Aura...
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'backend\\venv\\Scripts\\python.exe run.py' } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
echo Serveur arrete.
pause
