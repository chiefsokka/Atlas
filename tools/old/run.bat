@echo off
title Atlas - runner
cd /d "%~dp0"
echo Running cmds.cmd ... output is saved to run.log
call "%~dp0cmds.cmd" > "%~dp0run.log" 2>&1
echo.>> "%~dp0run.log"
echo RUN_DONE>> "%~dp0run.log"
echo Done.
timeout /t 3 >nul
