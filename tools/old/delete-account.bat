@echo off
cd /d "%~dp0"
echo === delete === > delete-account.log
node scripts\delete-account.mjs >> delete-account.log 2>&1
echo EXIT=%ERRORLEVEL% >> delete-account.log
