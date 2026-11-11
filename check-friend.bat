@echo off
rem Fetches GitHub (read-only, changes none of your files) and writes who committed what to check-friend.log.
cd /d "%~dp0"
echo === check === > check-friend.log
git fetch origin >> check-friend.log 2>&1
echo FETCH_EXIT=%ERRORLEVEL% >> check-friend.log
echo --- commits on origin/main that are not on your branch --- >> check-friend.log
git log HEAD..origin/main --format="%%h | %%an <%%ae> | %%ad | %%s" --date=short >> check-friend.log 2>&1
echo CHECK_DONE >> check-friend.log
