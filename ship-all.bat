@echo off
title Atlas db push + deploy
cd /d "%~dp0"
echo === db push === > ship-all.log
call npx prisma db push --skip-generate >> ship-all.log 2>&1
echo PUSH_EXIT=%ERRORLEVEL% >> ship-all.log
call npx prisma generate >> ship-all.log 2>&1
echo GEN_EXIT=%ERRORLEVEL% >> ship-all.log
echo === deploy === >> ship-all.log
call npx --yes vercel@latest deploy --prod --yes >> ship-all.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-all.log
echo SHIP_DONE >> ship-all.log
