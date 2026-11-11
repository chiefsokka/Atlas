@echo off
title Atlas deploy (auth)
cd /d "%~dp0"
echo === deploy === > ship-auth.log
call npx --yes vercel@latest deploy --prod --yes --force >> ship-auth.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-auth.log
echo SHIP_DONE >> ship-auth.log
