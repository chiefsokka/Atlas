@echo off
title Atlas import + deploy
cd /d "%~dp0"
echo === import === > ship-qb.log
node scripts\import-question-bank.cjs >> ship-qb.log 2>&1
echo IMPORT_EXIT=%ERRORLEVEL% >> ship-qb.log
echo === deploy === >> ship-qb.log
call npx --yes vercel@latest deploy --prod --yes >> ship-qb.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-qb.log
echo SHIP_DONE >> ship-qb.log
