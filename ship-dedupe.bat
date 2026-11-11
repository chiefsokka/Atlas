@echo off
title Atlas delete duplicate questions
cd /d "%~dp0"
echo === delete === > ship-dedupe.log
node scripts\delete-duplicate-questions.cjs >> ship-dedupe.log 2>&1
echo DELETE_EXIT=%ERRORLEVEL% >> ship-dedupe.log
echo ALL_DONE >> ship-dedupe.log
