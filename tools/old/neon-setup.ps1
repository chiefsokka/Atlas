Set-Location $PSScriptRoot
$log = Join-Path $PSScriptRoot "neon-setup.log"
Start-Transcript -Path $log -Force | Out-Null
$ErrorActionPreference = "Continue"

# Every step has a timeout, nothing asks for typing, and the child output is captured in the log.
function RunStep($label, $cmdline, $timeoutSec) {
  Write-Host "`n>>> $label"
  $out = Join-Path $PSScriptRoot "neon-live-out.txt"
  $err = Join-Path $PSScriptRoot "neon-live-err.txt"
  Remove-Item $out, $err -ErrorAction SilentlyContinue
  $p = Start-Process -FilePath "cmd.exe" -ArgumentList "/c $cmdline" -NoNewWindow -PassThru `
        -RedirectStandardOutput $out -RedirectStandardError $err
  $null = $p.Handle   # keep the handle so ExitCode is readable
  $finished = $p.WaitForExit($timeoutSec * 1000)
  if (-not $finished) {
    Write-Host "!!! timed out after $timeoutSec s"
    try { Stop-Process -Id $p.Id -Force } catch {}
  }
  foreach ($f in @($out, $err)) { if (Test-Path $f) { Get-Content $f | ForEach-Object { Write-Host $_ } } }
  $code = if ($finished) { $p.ExitCode } else { 124 }
  Write-Host "<<< exit code: $code"
  return $code
}

# 1) CLI availability
$neon = "neon"
if (-not (Get-Command neon -ErrorAction SilentlyContinue)) {
  RunStep "npm i -g neon@latest" "npm i -g neon@latest" 300 | Out-Null
  if (-not (Get-Command neon -ErrorAction SilentlyContinue)) { $neon = "npx --yes neon@latest" }
}
Write-Host "Using CLI: $neon"

# 2) Sign in only if not already signed in
$rc = RunStep "neon me" "$neon me" 60
if ($rc -ne 0) {
  Write-Host "`n*** Approve the Neon sign-in in your browser NOW. Waiting up to 5 minutes. ***"
  RunStep "neon login" "$neon login" 300 | Out-Null
  $rc = RunStep "neon me (re-check)" "$neon me" 60
  if ($rc -ne 0) { Write-Host "SETUP_FAILED_LOGIN"; Stop-Transcript | Out-Null; exit 1 }
}

# 3) Init + deploy
RunStep "neon init" "$neon init -y --org-id org-steep-resonance-80912922 --project-id delicate-art-77655635 --branch production --services postgres" 300 | Out-Null
RunStep "neon deploy" "$neon deploy" 600 | Out-Null

Write-Host "`nSETUP_DONE"
Stop-Transcript | Out-Null
