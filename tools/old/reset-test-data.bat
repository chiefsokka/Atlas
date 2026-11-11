@echo off
title Atlas reset test data
cd /d "%~dp0"
echo === reset === > reset-test-data.log
node scripts\reset-test-data.cjs >> reset-test-data.log 2>&1
echo RESET_EXIT=%ERRORLEVEL% >> reset-test-data.log
echo RESET_DONE >> reset-test-data.log
