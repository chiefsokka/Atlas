@echo off
cd /d "%~dp0.launchpad-ref"
echo === push link-existing branch === > "%~dp0connect-launchpad5.log"
git push -u origin atlas-link-existing >> "%~dp0connect-launchpad5.log" 2>&1
echo PUSH_EXIT=%ERRORLEVEL% >> "%~dp0connect-launchpad5.log"
echo CONNECT_DONE >> "%~dp0connect-launchpad5.log"
