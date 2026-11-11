@echo off
title Atlas db push only
cd /d "%~dp0"
echo === db push === > push-only.log
call npx prisma db push --skip-generate >> push-only.log 2>&1
echo PUSH_EXIT=%ERRORLEVEL% >> push-only.log
call npx prisma generate >> push-only.log 2>&1
echo GEN_EXIT=%ERRORLEVEL% >> push-only.log
echo PUSH_DONE >> push-only.log
