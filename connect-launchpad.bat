@echo off
cd /d "%~dp0.launchpad-ref"
echo === launchpad rebase and push === > "%~dp0connect-launchpad3.log"
git fetch origin >> "%~dp0connect-launchpad3.log" 2>&1
git rebase origin/master >> "%~dp0connect-launchpad3.log" 2>&1
echo REBASE_EXIT=%ERRORLEVEL% >> "%~dp0connect-launchpad3.log"
if errorlevel 1 ( git rebase --abort >> "%~dp0connect-launchpad3.log" 2>&1 & goto done )
git push origin atlas-integration:master >> "%~dp0connect-launchpad3.log" 2>&1
echo PUSHMASTER_EXIT=%ERRORLEVEL% >> "%~dp0connect-launchpad3.log"
:done
echo CONNECT_DONE >> "%~dp0connect-launchpad3.log"
