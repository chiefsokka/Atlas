@echo off
rem Pulls your friend's commits from GitHub into your local main (merge, no editor). Writes pull-now.log.
cd /d "%~dp0"
echo === pull === > pull-now.log
git tag restore/pre-pull-%date:~-4%%date:~4,2%%date:~7,2%-%time:~0,2%%time:~3,2% >> pull-now.log 2>&1
git fetch origin >> pull-now.log 2>&1
echo --- incoming --- >> pull-now.log
git log HEAD..origin/main --format="%%h | %%an | %%ad | %%s" --date=short >> pull-now.log 2>&1
git merge origin/main --no-edit >> pull-now.log 2>&1
echo MERGE_EXIT=%ERRORLEVEL% >> pull-now.log
git status --short >> pull-now.log 2>&1
echo PULL_DONE >> pull-now.log
