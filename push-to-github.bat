@echo off
cd /d "%~dp0"
echo.
echo  1) On github.com click New repository, name it "atlas", choose PRIVATE, leave it EMPTY (no README), click Create.
echo  2) Copy its URL, e.g. https://github.com/YOURNAME/atlas.git
echo.
set /p URL=Paste the repo URL here and press Enter:
git remote remove origin >nul 2>&1
git remote add origin %URL%
git branch -M main
git push -u origin main
echo.
echo PUSH_EXIT=%ERRORLEVEL%
pause
