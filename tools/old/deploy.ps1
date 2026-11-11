$ErrorActionPreference = "Continue"
Set-Location $PSScriptRoot
$vc = "npx --yes vercel@latest"
function V { & cmd.exe /c "$vc $($args -join ' ')" }

Write-Host "=== Atlas -> Vercel deploy (non-interactive) ==="

# 1) Vercel login (device flow: URL + code are printed here; approve it in the browser)
V whoami *> $null
if ($LASTEXITCODE -ne 0) {
  Write-Host "`n[1/5] Vercel login required..."
  V login
  V whoami
  if ($LASTEXITCODE -ne 0) { Write-Host "LOGIN_FAILED"; exit 1 }
} else { Write-Host "[1/5] Already signed in to Vercel." ; V whoami }

# 2) Read Neon URLs from .env
Write-Host "`n[2/5] Reading Neon connection strings from .env (values not printed)..."
$envMap = @{}
Get-Content ".env" | ForEach-Object { if ($_ -match '^\s*([A-Z0-9_]+)\s*=\s*(.*)$') { $envMap[$Matches[1]] = $Matches[2].Trim().Trim('"') } }
$dbUrl = $envMap["DATABASE_URL"]; $dbDirect = $envMap["DATABASE_URL_UNPOOLED"]
if (-not $dbUrl -or $dbUrl -notmatch "neon\.tech") { Write-Host "NOT_NEON"; exit 1 }

# 3) Link / create the project
Write-Host "`n[3/5] Linking Vercel project atlas-myp..."
V link --yes --project atlas-myp
if ($LASTEXITCODE -ne 0) { Write-Host "LINK_FAILED"; exit 1 }

# 4) Environment variables (production)
Write-Host "`n[4/5] Uploading environment variables..."
function AddEnv($name, $value) {
  if ([string]::IsNullOrWhiteSpace($value)) { return }
  $tmp = Join-Path $env:TEMP "vc-env-value.txt"
  [IO.File]::WriteAllText($tmp, $value)
  cmd.exe /c "$vc env add $name production --force < `"$tmp`"" 2>&1 | Out-Null
  Remove-Item $tmp -ErrorAction SilentlyContinue
  Write-Host "  set $name"
}
AddEnv "DATABASE_URL" $dbUrl
AddEnv "DATABASE_URL_UNPOOLED" $dbDirect
$bytes = New-Object byte[] 32
[Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($bytes)
AddEnv "NEXTAUTH_SECRET" ([Convert]::ToBase64String($bytes))
AddEnv "NEXTAUTH_URL" "https://atlas-myp.vercel.app"

$skip = @("DATABASE_URL","DATABASE_URL_UNPOOLED","NEON_BRANCH","NEXTAUTH_SECRET","NEXTAUTH_URL","STORAGE_DRIVER","REDIS_URL")
foreach ($k in $envMap.Keys) { if ($skip -notcontains $k) { AddEnv $k $envMap[$k] } }

# 5) Deploy to production
Write-Host "`n[5/5] Deploying to production (a few minutes)..."
$out = & cmd.exe /c "$vc deploy --prod --yes" 2>&1 | Tee-Object -Variable captured
$text = ($captured | Out-String)
$url = $null
if ($text -match "Aliased:\s*(https://\S+\.vercel\.app)") { $url = $Matches[1] }
elseif ($text -match "(https://[a-z0-9-]+\.vercel\.app)") { $url = $Matches[1] }
Write-Host "`nLIVE_URL=$url"
Write-Host "DEPLOY_DONE"
