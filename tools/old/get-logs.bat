@echo off
title Atlas - fetch recent server logs
cd /d "%~dp0"
echo === logs === > get-logs.log
call npx --yes vercel@latest logs --no-follow --since 30m --level error >> get-logs.log 2>&1
echo LOGS_DONE >> get-logs.log
echo Done. Tell Claude.
pause
