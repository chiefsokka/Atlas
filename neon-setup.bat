@echo off
title Atlas - Neon setup v2
:: close the stuck window from the earlier attempt
taskkill /f /fi "WINDOWTITLE eq Atlas - Neon setup" >nul 2>&1
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0neon-setup.ps1"
