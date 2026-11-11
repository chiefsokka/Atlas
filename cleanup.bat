@echo off
cd /d "%~dp0"
call node scripts\delete-ui-test-user.mjs > cleanup.log 2>&1
echo CLEANUP_EXIT=%ERRORLEVEL% >> cleanup.log
call dev.bat
