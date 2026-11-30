@echo off
cd /d "%~dp0"
echo === vercel info === > vercel-info.log
call npx --yes vercel@latest whoami >> vercel-info.log 2>&1
call npx --yes vercel@latest project ls >> vercel-info.log 2>&1
echo INFO_DONE >> vercel-info.log
