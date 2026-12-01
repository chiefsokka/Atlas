@echo off
title Atlas import questions
cd /d "%~dp0"
echo === import === > import-questions.log
call node scripts/import-question-bank.cjs >> import-questions.log 2>&1
echo IMPORT_EXIT=%ERRORLEVEL% >> import-questions.log
echo IMPORT_DONE >> import-questions.log
