@echo off
title Delete two test accounts
cd /d "%~dp0"
echo This permanently deletes farhanapoly@gmail.com.
choice /m "Continue"
if errorlevel 2 exit /b
node delete-test-users.mjs > delete-test-users.log 2>&1
type delete-test-users.log
echo.
pause
