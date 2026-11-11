@echo off
cd /d "%~dp0"
node scripts\add-exemplars.mjs > add-exemplars.log 2>&1
echo EXIT=%ERRORLEVEL% >> add-exemplars.log
echo DONE >> add-exemplars.log
