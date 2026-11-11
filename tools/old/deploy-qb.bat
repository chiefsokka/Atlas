@echo off
title Atlas redeploy
cd /d "%~dp0"
echo === deploy === > deploy-qb.log
call npx --yes vercel@latest deploy --prod --yes >> deploy-qb.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> deploy-qb.log
echo REDEPLOY_DONE >> deploy-qb.log
