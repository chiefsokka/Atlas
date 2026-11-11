@echo off
title Atlas db push
cd /d "%~dp0"
echo === db push === > dbpush.log
call npx prisma db push --skip-generate >> dbpush.log 2>&1
echo PUSH_EXIT=%ERRORLEVEL% >> dbpush.log
call npx prisma generate >> dbpush.log 2>&1
echo GEN_EXIT=%ERRORLEVEL% >> dbpush.log
echo DBPUSH_DONE >> dbpush.log
