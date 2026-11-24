@echo off
cd /d "%~dp0"
echo === teacher account === > teacher-account.log
node scripts\teacher-account.mjs >> teacher-account.log 2>&1
echo EXIT=%ERRORLEVEL% >> teacher-account.log
type teacher-account.log
rem the script holds the password: remove it once it has run successfully
findstr /C:"EXIT=0" teacher-account.log >nul && del scripts\teacher-account.mjs
pause
