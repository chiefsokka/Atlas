@echo off
title Atlas - add device limit column and set unlimited for one account
cd /d "%~dp0"
echo === push === > dbpush-devices.log
call npx prisma db push --accept-data-loss >> dbpush-devices.log 2>&1
echo PUSH_EXIT=%ERRORLEVEL% >> dbpush-devices.log
call npx prisma generate >> dbpush-devices.log 2>&1
echo GEN_EXIT=%ERRORLEVEL% >> dbpush-devices.log
node set-device-limit.mjs >> dbpush-devices.log 2>&1
echo DEVICES_DONE >> dbpush-devices.log
type dbpush-devices.log
pause
