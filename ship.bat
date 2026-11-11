@echo off
title Atlas ship
cd /d "%~dp0"
call node scripts\delete-ui-test-user.mjs > ship.log 2>&1
echo CLEANUP_EXIT=%ERRORLEVEL% >> ship.log
call npx --yes vercel@latest deploy --prod --yes >> ship.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship.log
echo SHIP_DONE >> ship.log
