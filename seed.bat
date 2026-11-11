@echo off
title Atlas seed
cd /d "%~dp0"
echo === seed === > seed.log
call npx tsx prisma/seed.ts >> seed.log 2>&1
echo SEED_EXIT=%ERRORLEVEL% >> seed.log
echo SEED_DONE >> seed.log
