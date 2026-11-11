@echo off
cd /d "%~dp0"
git push origin main --tags
echo PUSH_EXIT=%ERRORLEVEL% > push-now.log
pause
