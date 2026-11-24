@echo off
cd /d "%~dp0"
echo === approve teacher === > approve-teacher.log
node scripts\approve-teacher.mjs >> approve-teacher.log 2>&1
echo EXIT=%ERRORLEVEL% >> approve-teacher.log
type approve-teacher.log
pause
