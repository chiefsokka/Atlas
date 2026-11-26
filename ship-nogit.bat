@echo off
title Atlas deploy (without git metadata)
cd /d "%~dp0"
if exist .git-hidden (
  echo STOP: .git-hidden exists. A previous deploy was interrupted. Rename .git-hidden back to .git first. > ship-new.log
  echo DEPLOY_EXIT=1 >> ship-new.log
  echo DEPLOY_FINISHED >> ship-new.log
  pause
  exit /b 1
)
echo === deploy === > ship-new.log
if exist .git ren .git .git-hidden
call npx --yes vercel@latest deploy --prod --yes --force >> ship-new.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> ship-new.log
if exist .git-hidden ren .git-hidden .git
echo DEPLOY_FINISHED >> ship-new.log
echo.
echo Last lines of the log:
powershell -NoProfile -Command "Get-Content ship-new.log -Tail 12"
pause
