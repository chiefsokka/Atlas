@echo off
title Atlas dev
cd /d "%~dp0"
for /f "tokens=5" %%P in ('netstat -ano ^| findstr :3000 ^| findstr LISTENING') do taskkill /F /PID %%P >nul 2>&1
if exist .next rmdir /s /q .next
call npm run dev > dev.log 2>&1
