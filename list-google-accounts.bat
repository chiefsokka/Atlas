@echo off
title Atlas: list Google-linked accounts (read-only)
cd /d "%~dp0"
echo === google accounts (read-only) === > list-google-accounts.log
node scripts\list-google-accounts.mjs >> list-google-accounts.log 2>&1
echo EXIT=%ERRORLEVEL% >> list-google-accounts.log
type list-google-accounts.log
pause
