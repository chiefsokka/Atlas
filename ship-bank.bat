@echo off
title Atlas delete duplicates + import new question bank
cd /d "%~dp0"
echo === delete === > ship-bank.log
node scripts\delete-duplicate-questions.cjs >> ship-bank.log 2>&1
echo DELETE_EXIT=%ERRORLEVEL% >> ship-bank.log
echo === import === >> ship-bank.log
node scripts\import-question-bank.cjs >> ship-bank.log 2>&1
echo IMPORT_EXIT=%ERRORLEVEL% >> ship-bank.log
echo ALL_DONE >> ship-bank.log
