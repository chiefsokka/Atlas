@echo off
title Atlas add exemplar + deploy
cd /d "%~dp0"
echo === add exemplar === > ship-exemplar.log
node add-exemplar.mjs >> ship-exemplar.log 2>&1
echo SEED_EXIT=%ERRORLEVEL% >> ship-exemplar.log
echo === deploy === >> ship-exemplar.log
call npx --yes vercel@latest deploy --prod --yes --force >> ship-exemplar.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-exemplar.log
echo SHIP_DONE >> ship-exemplar.log
