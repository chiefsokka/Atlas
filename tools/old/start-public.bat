@echo off
title Atlas - Publish via Cloudflare Tunnel
cd /d "%~dp0"

echo ===================================================
echo   Atlas - Publish to a public URL (Cloudflare)
echo ===================================================
echo.

REM --- 0) Clean up anything left from a previous run ---
echo [0/3] Cleaning up previous tunnels / dev servers...
taskkill /f /im cloudflared.exe >nul 2>&1
for /f "tokens=5" %%a in ('netstat -aon ^| findstr ":3000" ^| findstr "LISTENING"') do taskkill /f /pid %%a >nul 2>&1
echo.

REM --- 1) Download cloudflared if we don't have it ---
if exist "cloudflared.exe" (
  echo [1/3] cloudflared.exe already present.
) else (
  echo [1/3] Downloading cloudflared ^(one-time^)...
  powershell -NoProfile -Command "Invoke-WebRequest -Uri 'https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe' -OutFile 'cloudflared.exe'"
)
echo.

REM --- 2) Start the Next.js dev server in its own window ---
echo [2/3] Starting Atlas dev server on http://localhost:3000 ...
start "Atlas Dev Server" cmd /k "npm run dev"

echo        Waiting 30s for the server to compile...
timeout /t 30 /nobreak >nul
echo.

REM --- 3) Open the public tunnel (output is saved to tunnel.log) ---
echo [3/3] Opening public tunnel.
echo        Your public link will be saved to tunnel.log in this folder
echo        and shown below within a few seconds.
echo        *** KEEP THIS WINDOW OPEN to keep the site online. ***
echo.
del /q "tunnel.log" >nul 2>&1
cloudflared.exe tunnel --protocol http2 --url http://localhost:3000 > "tunnel.log" 2>&1

echo.
echo Tunnel closed. The public link is no longer active.
pause
