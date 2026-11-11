@echo off
title Atlas redeploy
cd /d "%~dp0"
echo === deploy === > redeploy.log
call npx --yes vercel@latest deploy --prod --yes >> redeploy.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> redeploy.log
echo REDEPLOY_DONE >> redeploy.log
