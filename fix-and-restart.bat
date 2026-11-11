@echo off
title Atlas - Clear Cache & Restart
echo ============================================
echo  Clearing .next cache and restarting...
echo ============================================
echo.

cd /d "%~dp0"

:: Kill any existing dev server on port 3000
echo Stopping any running dev server...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":3000"') do taskkill /f /pid %%a 2>nul

:: Clear Next.js build cache
echo Clearing .next folder...
if exist ".next" rmdir /s /q ".next"

echo.
echo Cache cleared! Starting fresh dev server...
echo.
npm run dev
pause
