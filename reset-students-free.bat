@echo off
title Atlas - reset students to free
cd /d "%~dp0"
echo === reset === > reset-students-free.log
call node scripts\reset-students-free.mjs >> reset-students-free.log 2>&1
echo EXIT=%ERRORLEVEL% >> reset-students-free.log
echo RESET_FINISHED >> reset-students-free.log
