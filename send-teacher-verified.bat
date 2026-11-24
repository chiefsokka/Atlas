@echo off
cd /d "%~dp0"
set /p RESEND_API_KEY=Paste the Resend key (right-click to paste) and press Enter:
node scripts\send-teacher-verified.mjs > send-teacher-verified.log 2>&1
type send-teacher-verified.log
pause
