@echo off
cd /d "%~dp0"
echo === connect launchpad === > connect-launchpad.log
call npx --yes vercel@latest env rm LAUNCHPAD_SSO_SECRET production --yes >> connect-launchpad.log 2>&1
call npx --yes vercel@latest env add LAUNCHPAD_SSO_SECRET production < launchpad-secret.txt >> connect-launchpad.log 2>&1
echo ENV_EXIT=%ERRORLEVEL% >> connect-launchpad.log
git -C .launchpad-ref push origin atlas-integration:main >> connect-launchpad.log 2>&1
echo PUSHMAIN_EXIT=%ERRORLEVEL% >> connect-launchpad.log
echo CONNECT_DONE >> connect-launchpad.log
