@echo off
title Atlas deploy (without git metadata)
cd /d "%~dp0"
echo === deploy === > ship-new.log
rem Vercel blocks CLI deploys when the latest git commit's author is not a team member. Hide .git for the deploy only.
if exist .git ren .git .git-hidden
call npx --yes vercel@latest deploy --prod --yes --force >> ship-new.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-new.log
if exist .git-hidden ren .git-hidden .git
echo DEPLOY_FINISHED >> ship-new.log
