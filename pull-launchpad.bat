@echo off
cd /d "%~dp0"
echo === pull launchpad === > pull-launchpad.log
if exist .launchpad-ref\.git (
  git -C .launchpad-ref pull --ff-only >> pull-launchpad.log 2>&1
) else (
  git clone https://github.com/AhmadAayan/launchpad.git .launchpad-ref >> pull-launchpad.log 2>&1
)
echo PULL_EXIT=%ERRORLEVEL% >> pull-launchpad.log
echo PULL_DONE >> pull-launchpad.log
