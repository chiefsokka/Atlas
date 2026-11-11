@echo off
title Atlas import + deploy
cd /d "%~dp0"
echo === import === > ship-import.log
node scripts\import-question-bank.cjs >> ship-import.log 2>&1
echo IMPORT_EXIT=%ERRORLEVEL% >> ship-import.log
call npx --yes vercel@latest deploy --prod --yes --force >> ship-import.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-import.log
echo ALL_DONE >> ship-import.log
