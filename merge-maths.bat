@echo off
cd /d "%~dp0"
node scripts\merge-std-maths.cjs > merge-maths.log 2>&1
echo MERGE_EXIT=%ERRORLEVEL% >> merge-maths.log
