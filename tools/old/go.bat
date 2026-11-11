@echo off
title Atlas - go
cd /d "%~dp0"
call "%~dp0cmds.cmd" > "%~dp0run.log" 2>&1
echo RUN_DONE>> "%~dp0run.log"
