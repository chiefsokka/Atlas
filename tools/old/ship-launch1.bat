@echo off
title Atlas launch batch 1 (db push + deploy)
cd /d "%~dp0"
echo === push === > ship-launch1.log
call npx prisma db push >> ship-launch1.log 2>&1
set PUSHX=%ERRORLEVEL%
echo PUSH_EXIT=%PUSHX% >> ship-launch1.log
if not "%PUSHX%"=="0" (echo ABORTED_NO_DEPLOY >> ship-launch1.log & echo LAUNCH1_DONE >> ship-launch1.log & goto :eof)
call npx prisma generate >> ship-launch1.log 2>&1
echo === deploy === >> ship-launch1.log
call npx --yes vercel@latest deploy --prod --yes --force >> ship-launch1.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-launch1.log
echo LAUNCH1_DONE >> ship-launch1.log
