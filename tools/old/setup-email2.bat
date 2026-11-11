@echo off
title Atlas - finish email setup
cd /d "%~dp0"
echo.
echo  Close any other black Atlas window first.
echo  Paste the Gmail app password (16 letters, spaces fine).
echo.
set /p PW=App password:
set PW=%PW: =%
if "%PW%"=="" (
  echo Nothing entered.
  pause
  exit /b 1
)
echo === email setup 2 === > setup-email2.log
call npx --yes vercel@latest env rm EMAIL_FROM production --yes >> setup-email2.log 2>&1
(echo Atlas ^<atlasmyp@gmail.com^>)| call npx --yes vercel@latest env add EMAIL_FROM production --sensitive >> setup-email2.log 2>&1
call npx --yes vercel@latest env rm SMTP_PASS production --yes >> setup-email2.log 2>&1
(echo %PW%)| call npx --yes vercel@latest env add SMTP_PASS production --sensitive >> setup-email2.log 2>&1
echo === env list === >> setup-email2.log
call npx --yes vercel@latest env ls production >> setup-email2.log 2>&1
echo Redeploying...
call npx --yes vercel@latest deploy --prod --yes --force >> setup-email2.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> setup-email2.log
echo EMAIL_SETUP_DONE >> setup-email2.log
set PW=
echo.
echo Done. You can close this window.
pause
