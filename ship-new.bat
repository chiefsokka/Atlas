@echo off
title Atlas deploy (compass preview)
cd /d "%~dp0"
echo === deploy === > ship-new.log
call npx --yes vercel@latest deploy --prod --yes --force >> ship-new.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-new.log
echo DEPLOY_FINISHED >> ship-new.log
