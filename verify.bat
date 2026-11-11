@echo off
title Atlas verify
cd /d "%~dp0"
echo === stop dev server on :3000 === > verify.log
for /f "tokens=5" %%P in ('netstat -ano ^| findstr :3000 ^| findstr LISTENING') do taskkill /F /PID %%P >> verify.log 2>&1
echo === tsc === >> verify.log
call npx tsc --noEmit >> verify.log 2>&1
echo TSC_EXIT=%ERRORLEVEL% >> verify.log
echo === next build === >> verify.log
if exist .next rmdir /s /q .next
call npm run build >> verify.log 2>&1
echo BUILD_EXIT=%ERRORLEVEL% >> verify.log
echo VERIFY_DONE >> verify.log
call dev.bat
