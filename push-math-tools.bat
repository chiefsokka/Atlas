@echo off
cd /d "%~dp0atlas-math-tools"
where gh >nul 2>nul
if %errorlevel%==0 (
  gh repo create chiefsokka/atlas-math-tools --private --source=. --remote=origin --push
) else (
  git remote remove origin >nul 2>nul
  git remote add origin https://github.com/chiefsokka/atlas-math-tools.git
  echo.
  echo GitHub CLI not found. Create an EMPTY private repo named atlas-math-tools on github.com/new first, then press a key.
  pause
  git push -u origin main
)
echo.
pause
