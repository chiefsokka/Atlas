@echo off
title Atlas deploy
cd /d "%~dp0"
echo === deploy === > ship-redeploy.log
call npx --yes vercel@latest deploy --prod --yes --force >> ship-redeploy.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-redeploy.log
echo DEPLOY_FINISHED >> ship-redeploy.log
