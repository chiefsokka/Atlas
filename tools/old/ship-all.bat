@echo off
title Atlas: exemplars + questions + deploy
cd /d "%~dp0"
echo === ship-all === > ship-all.log
call node scripts\add-exemplars.mjs >> ship-all.log 2>&1
echo EXEMPLARS_EXIT=%ERRORLEVEL% >> ship-all.log
call node scripts\import-question-bank.cjs >> ship-all.log 2>&1
echo IMPORT_EXIT=%ERRORLEVEL% >> ship-all.log
call npx --yes vercel@latest deploy --prod --yes --force >> ship-all.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-all.log
echo SHIP_ALL_FINISHED >> ship-all.log
