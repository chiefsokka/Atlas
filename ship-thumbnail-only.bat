@echo off
title Atlas: deploy the new link thumbnail only
cd /d "%~dp0"
set "SRC=%~dp0"
set "TMPD=%TEMP%\atlas-thumbnail-deploy"
set "LOG=%~dp0ship-thumbnail.log"
echo === thumbnail-only deploy === > "%LOG%"

rem 1) a clean copy of the site as it was BEFORE the teacher-ID and other unfinished work (saved restore point)
if exist "%TMPD%" rmdir /s /q "%TMPD%"
mkdir "%TMPD%"
git archive restore/2026-11-24-2101-teacher-id-ai | tar -x -C "%TMPD%" >> "%LOG%" 2>&1
if errorlevel 1 ( echo COPY_FAILED >> "%LOG%" & echo DEPLOY_EXIT=1 >> "%LOG%" & type "%LOG%" & pause & exit /b 1 )

rem 2) put only the thumbnail files on top
copy /y "%SRC%app\og-compass.jpg" "%TMPD%\app\og-compass.jpg" >> "%LOG%" 2>&1
copy /y "%SRC%lib\og-art.tsx" "%TMPD%\lib\og-art.tsx" >> "%LOG%" 2>&1
copy /y "%SRC%app\opengraph-image.tsx" "%TMPD%\app\opengraph-image.tsx" >> "%LOG%" 2>&1
copy /y "%SRC%app\twitter-image.tsx" "%TMPD%\app\twitter-image.tsx" >> "%LOG%" 2>&1

rem 2b) the logo images used by the email signature (served at /brand/...)
if not exist "%TMPD%\public\brand" mkdir "%TMPD%\public\brand"
copy /y "%SRC%public\brand\*.png" "%TMPD%\public\brand\" >> "%LOG%" 2>&1

rem 3) link to the same Vercel project and deploy to production
xcopy "%SRC%.vercel" "%TMPD%\.vercel\" /e /i /y >> "%LOG%" 2>&1
cd /d "%TMPD%"
call npx --yes vercel@latest deploy --prod --yes --force >> "%LOG%" 2>&1
echo DEPLOY_EXIT=%ERRORLEVEL% >> "%LOG%"
cd /d "%SRC%"
echo DEPLOY_FINISHED >> "%LOG%"
type "%LOG%"
pause
