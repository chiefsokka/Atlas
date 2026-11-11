@echo off
title Atlas db push auth
cd /d "%~dp0"
echo === db push === > dbpush-auth.log
call npx prisma db push --skip-generate --accept-data-loss >> dbpush-auth.log 2>&1
echo PUSH_EXIT=%ERRORLEVEL% >> dbpush-auth.log
call npx prisma generate >> dbpush-auth.log 2>&1
echo GEN_EXIT=%ERRORLEVEL% >> dbpush-auth.log
echo PUSH_DONE >> dbpush-auth.log
