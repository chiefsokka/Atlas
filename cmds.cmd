@echo off
cd /d "%~dp0design-concept"
for %%Q in ("antique atlas map plate" "nautical chart engraving" "terrestrial globe gores" "celestial atlas star chart" "relief topographic map") do (
  echo ================ %%Q ================
  node _taste\scripts\assets.mjs %%Q --limit 6 --orientation landscape
)
echo ===== finished =====
