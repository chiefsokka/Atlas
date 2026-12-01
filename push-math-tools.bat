@echo off
cd /d "%~dp0atlas-math-tools"
git remote remove origin >nul 2>nul
git remote add origin https://github.com/chiefsokka/math-dev-tools.git
git branch -M main
git push -u origin main
echo.
echo Exit code: %errorlevel%
pause
