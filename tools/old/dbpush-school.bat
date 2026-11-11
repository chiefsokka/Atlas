@echo off
title Atlas - add school columns
cd /d "%~dp0"
echo === push === > dbpush-school.log
call npx prisma db push >> dbpush-school.log 2>&1
echo PUSH_EXIT=%ERRORLEVEL% >> dbpush-school.log
call npx prisma generate >> dbpush-school.log 2>&1
echo GEN_EXIT=%ERRORLEVEL% >> dbpush-school.log
echo SCHOOL_DONE >> dbpush-school.log
type dbpush-school.log
