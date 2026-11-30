@echo off
cd /d "%~dp0.launchpad-ref"
echo === push launchpad === > "%~dp0push-launchpad.log"
git push -u origin atlas-integration >> "%~dp0push-launchpad.log" 2>&1
echo PUSH_BRANCH_EXIT=%ERRORLEVEL% >> "%~dp0push-launchpad.log"
echo PUSH_DONE >> "%~dp0push-launchpad.log"
