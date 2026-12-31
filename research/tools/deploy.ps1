# Install the pst_encounters WeiDU mod into one or more game folders.
#
# Modeled on research/tools/mapgen/sbinstall.py (the sandbox installer) and D:\pst-ee-forever's
# tools/deploy.ps1 wrapper. For each target folder it:
#   1. closes a running Torment (file locks),
#   2. syncs mod/pst_encounters/ into <game>\pst_encounters (WeiDU's backup\ folder is kept,
#      so a reinstall can uninstall the previous copy first - deleting it stacks the world hook),
#   3. force-uninstalls every frequency component (they share one SUBCOMPONENT group; WeiDU
#      will not swap them in place), then force-installs the chosen one.
#
# Usage:
#   research\tools\deploy.ps1                          # sandbox + the owner's GOG install, component 4
#   research\tools\deploy.ps1 -Component 1            # a different frequency (0 rare .. 4 guaranteed)
#   research\tools\deploy.ps1 -Game 'D:\some\game'    # deploy to one folder only (repeatable)
#   research\tools\deploy.ps1 -Remove                 # uninstall the mod from the targets
#
# WeiDU is pinned to 2.49 (owner decision 2026-12-20). The pinned binary lives at
# E:\pst-mapgen\dl\weidu249\...; if it is missing, an existing setup-pst_encounters.exe
# (a renamed WeiDU 2.49) from a target folder is used instead.

param(
  [string[]]$Game = @(
    'D:\pst-encounters\sandbox\pstee',
    'C:\GOG Games\Planescape Torment - Enhanced Edition'
  ),
  [ValidatePattern('^[0-4]$')]
  [string]$Component = '4',   # tp2 component: 0 rare, 1 normal, 2 frequent, 3 very frequent, 4 guaranteed
  [switch]$NoMausoleum,         # leave the optional Mausoleum component (10) out
  [switch]$NoHiveCasters,       # leave the optional Hive casters component (11) out
  [switch]$NoTenement,          # leave the optional Tenement of Thugs component (12) out
  [switch]$NoDustmanCasters,    # leave the optional Dustman casters component (13) out
  [switch]$NoCollectorMages,     # leave the optional Collector mages component (14) out
  [switch]$NoCatacombs,          # leave the optional Catacombs component (15) out
  [switch]$NoTrashWarrens,       # leave the optional Trash Warrens thugs component (16) out
  [switch]$NoRavelsMaze,         # leave the optional Ravel's Maze component (17) out
  [switch]$NoAlley,              # leave the optional Alley of Dangerous Angles component (18) out
  [switch]$NoUndersigil,         # leave the optional Undersigil component (19) out
  [switch]$NoCurst,              # leave the optional Curst component (20) out
  [switch]$NoWereratShamans,     # leave the optional Wererat shamans component (21) out
  [switch]$NoWereratMages,       # leave the optional Wererat mages component (22) out
  [switch]$NoBaator,             # leave the optional Baator and Outlands component (23) out
  [switch]$NoEscapedPrisoners,    # leave the optional escaped prisoners component (24) out
  [switch]$NoDeadNations,         # leave the optional Dead Nations component (25) out
  [switch]$Remove
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)   # D:\pst-encounters
$src  = Join-Path $root 'mod\pst_encounters'
$all  = @('25', '24', '23', '22', '21', '20', '19', '18', '17', '16', '15', '14', '13', '12', '11', '10', '4', '3', '2', '1', '0')   # uninstall order: every component

if (-not (Test-Path (Join-Path $src 'pst_encounters.tp2'))) { Write-Host "missing mod source: $src"; exit 1 }

# --- WeiDU 2.49 binary -------------------------------------------------------
$weidu = 'E:\pst-mapgen\dl\weidu249\x\WeiDU-Windows\weidu.exe'
if (-not (Test-Path $weidu)) {
  foreach ($g in $Game) {
    $p = Join-Path $g 'setup-pst_encounters.exe'
    if (Test-Path $p) { $weidu = $p; break }
  }
}
if (-not (Test-Path $weidu)) { Write-Host 'no WeiDU 2.49 binary found (E:\pst-mapgen\dl\weidu249 or a setup-pst_encounters.exe)'; exit 1 }

# --- close the game (any folder may hold it) ---------------------------------
Get-Process -Name Torment -ErrorAction SilentlyContinue | ForEach-Object {
  Write-Host "closing Torment (pid $($_.Id))"
  Stop-Process -Id $_.Id -Confirm:$false -ErrorAction SilentlyContinue
  $_.WaitForExit(10000) | Out-Null
}

function Invoke-WeiDU([string]$game, [string[]]$weiduArgs) {
  Push-Location $game
  $prev = $ErrorActionPreference
  try {
    # native-command stderr must not stop the script; WeiDU's own exit code decides
    $ErrorActionPreference = 'Continue'
    $out = & (Join-Path $game 'setup-pst_encounters.exe') --game . --language 0 --no-exit-pause --noautoupdate `
           pst_encounters/pst_encounters.tp2 @weiduArgs 2>&1 | Out-String
    $code = $LASTEXITCODE
    $ErrorActionPreference = $prev
  } catch {
    $code = 1
    Write-Host "  weidu call failed: $_"
  } finally { $ErrorActionPreference = $prev; Pop-Location }
  foreach ($l in ($out -split "`r?`n")) {
    if ($l -match 'INSTALLED|REMOVED|ERROR|WARNING|FAIL') { Write-Host "  $l" }
  }
  return $code
}

$failed = $false
foreach ($g in $Game) {
  Write-Host "== $g"
  if (-not (Test-Path (Join-Path $g 'chitin.key'))) { Write-Host "  not a game folder (no chitin.key), skipped"; $failed = $true; continue }

  # 1. sync the mod folder (keep WeiDU's backup\). Copy the CONTENTS of $src into $dst:
  # Copy-Item $src $dst would copy $src INTO the existing $dst (nested pst_encounters\pst_encounters),
  # which is exactly how the first deploy broke the sandbox on 2026-12-21.
  $dst = Join-Path $g 'pst_encounters'
  if (Test-Path $dst) {
    Get-ChildItem $dst -Force | Where-Object { $_.Name -ne 'backup' } | ForEach-Object {
      Remove-Item $_.FullName -Recurse -Force -Confirm:$false
    }
  } else {
    New-Item -ItemType Directory -Force $dst | Out-Null
  }
  Copy-Item (Join-Path $src '*') $dst -Recurse -Force
  if (-not (Test-Path (Join-Path $dst 'pst_encounters.tp2'))) { Write-Host "  sync broken: no tp2 in $dst"; $failed = $true; continue }

  # 2. setup binary + weidu.conf
  $exe = Join-Path $g 'setup-pst_encounters.exe'
  if (-not (Test-Path $exe)) { Copy-Item $weidu $exe -Force }
  if (-not (Test-Path (Join-Path $g 'weidu.conf'))) { Set-Content (Join-Path $g 'weidu.conf') 'lang_dir = en_US' }

  # 3. uninstall the previous copy, then install
  $code = Invoke-WeiDU $g (@('--force-uninstall-list') + $all)
  if ($code -ne 0) { Write-Host "  uninstall failed (exit $code)"; $failed = $true; continue }
  if ($Remove) { Write-Host '  removed'; continue }
  $want = @($Component); if (-not $NoMausoleum) { $want += '10' }
  if (-not $NoHiveCasters) { $want += '11' }
  if (-not $NoTenement) { $want += '12' }
  if (-not $NoDustmanCasters) { $want += '13' }
  if (-not $NoCollectorMages) { $want += '14' }
  if (-not $NoCatacombs) { $want += '15' }
  if (-not $NoTrashWarrens) { $want += '16' }
  if (-not $NoRavelsMaze) { $want += '17' }
  if (-not $NoAlley) { $want += '18' }
  if (-not $NoUndersigil) { $want += '19' }
  if (-not $NoCurst) { $want += '20' }
  if (-not $NoWereratShamans) { $want += '21' }
  if (-not $NoWereratMages) { $want += '22' }
  if (-not $NoBaator) { $want += '23' }
  if (-not $NoEscapedPrisoners) { $want += '24' }
  if (-not $NoDeadNations) { $want += '25' }
  $code = Invoke-WeiDU $g (@('--force-install-list') + $want)
  if ($code -ne 0) { Write-Host "  install failed (exit $code)"; $failed = $true; continue }
  Write-Host "  ok (components $($want -join ', '))"
}

if ($failed) { Write-Host 'deploy: FAILED (see above)'; exit 1 }
Write-Host 'deploy: ok'