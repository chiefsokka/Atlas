@echo off
title Atlas: delete name-matched accounts (asks for confirmation)
cd /d "%~dp0"
node scripts\delete-name-matches.mjs
pause
