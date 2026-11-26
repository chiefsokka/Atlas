@echo off
title Atlas: list accounts matching names (read-only)
cd /d "%~dp0"
echo === list matches (read-only) === > list-name-matches.log
node scripts\list-name-matches.mjs >> list-name-matches.log 2>&1
echo EXIT=%ERRORLEVEL% >> list-name-matches.log
type list-name-matches.log
pause
