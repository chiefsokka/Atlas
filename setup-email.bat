@echo off
title Atlas - turn on welcome emails (Gmail)
cd /d "%~dp0"
echo.
echo  Atlas welcome emails via atlasmyp@gmail.com
echo  -------------------------------------------
echo  You need a Gmail APP PASSWORD (not your normal password):
echo    1. myaccount.google.com/security  -^> turn on 2-Step Verification
echo    2. myaccount.google.com/apppasswords -^> create one named "Atlas"
echo    3. Paste the 16 characters below (spaces are fine)
echo.
set /p PW=App password:
set PW=%PW: =%
if "%PW%"=="" (
  echo No password entered. Nothing changed.
  pause
  exit /b 1
)

echo === email setup === > setup-email.log
for %%V in (SMTP_HOST:smtp.gmail.com SMTP_PORT:587 SMTP_USER:atlasmyp@gmail.com) do (
  for /f "tokens=1,2 delims=:" %%A in ("%%V") do (
    call npx --yes vercel@latest env rm %%A production --yes >> setup-email.log 2>&1
    (echo %%B)| call npx --yes vercel@latest env add %%A production >> setup-email.log 2>&1
  )
)
call npx --yes vercel@latest env rm EMAIL_FROM production --yes >> setup-email.log 2>&1
(echo Atlas ^<atlasmyp@gmail.com^>)| call npx --yes vercel@latest env add EMAIL_FROM production >> setup-email.log 2>&1
call npx --yes vercel@latest env rm SMTP_PASS production --yes >> setup-email.log 2>&1
(echo %PW%)| call npx --yes vercel@latest env add SMTP_PASS production >> setup-email.log 2>&1

echo Redeploying...
call npx --yes vercel@latest deploy --prod --yes >> setup-email.log 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> setup-email.log
echo EMAIL_SETUP_DONE >> setup-email.log
set PW=
echo.
echo Done. New sign-ups now get a welcome email. See setup-email.log if anything failed.
pause
