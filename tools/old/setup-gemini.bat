@echo off
title Atlas - Gemini key
cd /d "%~dp0"
rem Key supplied by the owner. Rotate it at aistudio.google.com/apikey if it was ever shared, then edit the line below.
set GKEY=AQ.Ab8RN6KiDPiMZ8dxD3V3w7hCZIxxu8BGcQ2y1ZPb78aehHT6pw

echo === gemini setup === > setup-gemini.log
call npx --yes vercel@latest env rm GEMINI_API_KEY production --yes >> setup-gemini.log 2>&1
(echo %GKEY%)| call npx --yes vercel@latest env add GEMINI_API_KEY production >> setup-gemini.log 2>&1
call npx --yes vercel@latest env rm GEMINI_MODEL production --yes >> setup-gemini.log 2>&1
(echo gemini-3-flash-preview)| call npx --yes vercel@latest env add GEMINI_MODEL production >> setup-gemini.log 2>&1

findstr /v /b "GEMINI_API_KEY=" .env.local > .env.local.tmp 2>nul
if exist .env.local.tmp move /y .env.local.tmp .env.local >nul
echo GEMINI_API_KEY=%GKEY%>> .env.local

echo Redeploying...
call npx --yes vercel@latest deploy --prod --yes >> setup-gemini.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> setup-gemini.log
echo GEMINI_SETUP_DONE >> setup-gemini.log
set GKEY=
echo.
echo Done. See setup-gemini.log if anything failed.
pause
