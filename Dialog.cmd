@echo off
setlocal
cd /d "%~dp0" || exit /b 1
py -3 -B -m dialog
if errorlevel 1 pause
