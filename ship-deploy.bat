@echo off
title Atlas deploy
cd /d "%~dp0"
echo === deploy === > ship-deploy.log
call npx --yes vercel@latest deploy --prod --yes --force >> ship-deploy.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-deploy.log
echo DEPLOY_FINISHED >> ship-deploy.log
