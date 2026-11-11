@echo off
cd /d "%~dp0"
node scripts\retire-subjects.cjs > retire-subjects.log 2>&1
type retire-subjects.log
pause
