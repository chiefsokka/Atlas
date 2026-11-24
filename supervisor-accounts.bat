@echo off
cd /d "%~dp0"
echo === supervisor accounts === > supervisor-accounts.log
node scripts\supervisor-accounts.mjs >> supervisor-accounts.log 2>&1
echo EXIT=%ERRORLEVEL% >> supervisor-accounts.log
type supervisor-accounts.log
rem the script holds the password: remove it once it has run successfully
findstr /C:"EXIT=0" supervisor-accounts.log >nul && del scripts\supervisor-accounts.mjs
pause
