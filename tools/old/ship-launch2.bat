@echo off
title Atlas: reset students to free + deploy
cd /d "%~dp0"
echo === reset === > ship-launch2.log
echo RESET_EXIT=%ERRORLEVEL% >> ship-launch2.log
echo === deploy === >> ship-launch2.log
call npx --yes vercel@latest deploy --prod --yes --force >> ship-launch2.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-launch2.log
echo LAUNCH2_DONE >> ship-launch2.log
