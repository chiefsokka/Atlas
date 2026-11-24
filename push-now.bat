@echo off
cd /d "%~dp0"
git add -A
git commit -m "Add pull-now.bat and pending files"
git push origin main --tags
echo PUSH_EXIT=%ERRORLEVEL% > push-now.log
pause
