# Records real fights for the Mausoleum and Hive caster Shorts in the GOG game with PST:EE Forever's recorder (that repo is
# only read). The fights play naturally: nobody's hit points, level or stats are touched, the party plays itself with a plan
# (PSTF_TBC_AUTOPARTY=2). Baldur.lua, pst_forever.ini and the auto-save are put back afterwards. Nothing is saved in game.
#   research\tools\showcase\record_natural.ps1 -Clip necromancer [-Take 2] [-Dry]     -Dry = no video, combat.log and shots only
# Then: python -I research/tools/showcase/make_natural.py mausoleum|hive [--preview]
param([Parameter(Mandatory)][string]$Clip, [switch]$Dry, [int]$Take = 1, [string]$Out = 'E:\pst-mapgen\rec\natural',
      [string]$Forever = 'D:\pst-ee-forever', [string]$Game = 'C:\GOG Games\Planescape Torment - Enhanced Edition',
      [string]$Docs = (Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Planescape Torment - Enhanced Edition'))
$ErrorActionPreference = 'Stop'
for ($w = 0; $w -lt 20 -and (Get-Process Torment -ErrorAction SilentlyContinue); ++$w) { Start-Sleep 1 }  # the last take may still be closing
if (Get-Process Torment -ErrorAction SilentlyContinue) { Write-Host 'natural: the game is running, close it first'; exit 2 }
New-Item -ItemType Directory -Force $Out | Out-Null
# save, then the CLIP table of natural_clip.lua
$clips = Get-Content (Join-Path $PSScriptRoot 'natural_clips.json') -Raw | ConvertFrom-Json
$c = $clips.$Clip
if (-not $c) { Write-Host "natural: no clip '$Clip' in natural_clips.json"; exit 2 }
$name = "${Clip}_$Take"
$lua = Join-Path $Out "$name.lua"
$text = "CLIP = $($c.lua)`n" + [IO.File]::ReadAllText("$Forever\tools\showcase\bg3_lib.lua") + "`n" +
        [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'natural_clip.lua'))
[IO.File]::WriteAllText($lua, $text, (New-Object Text.UTF8Encoding $false))
$keep = @{}
foreach ($f in (Join-Path $Docs 'Baldur.lua'), (Join-Path $Game 'pst_forever\pst_forever.ini'), (Join-Path $Game 'pst_forever\config_tool.ini')) {
  if (Test-Path $f) { $keep[$f] = [IO.File]::ReadAllBytes($f) }
}
$auto = Join-Path $Docs 'save\000000000-Auto-Save'
$autoKeep = Join-Path $Out 'auto-save.keep'
if (Test-Path $autoKeep) { Write-Host "natural: $autoKeep is still there from a run that broke off: put it back first"; exit 2 }
if (Test-Path $auto) { Copy-Item $auto $autoKeep -Recurse }
$code = 1
try {
  $b = Join-Path $Docs 'Baldur.lua'
  $t = [IO.File]::ReadAllText($b) -replace "('Volume Music',')\d+", '${1}0'
  [IO.File]::WriteAllText($b, $t, (New-Object Text.UTF8Encoding $false))
  $i = Join-Path $Game 'pst_forever\pst_forever.ini'
  $t = [IO.File]::ReadAllText($i) -replace '(?m)^(dice_panel)=1', '$1=0'
  [IO.File]::WriteAllText($i, $t, (New-Object Text.UTF8Encoding $false))
  Add-Type -AssemblyName System.Windows.Forms
  $scr = [Windows.Forms.Screen]::PrimaryScreen.Bounds
  [Windows.Forms.Cursor]::Position = New-Object Drawing.Point(($scr.Width * 0.95), ($scr.Height * 0.7))
  $envc = @{PSTF_TEST_TICK = '1'; PSTF_TBC_AUTOPARTY = '2'; PSTF_DLG_TEST = '1'}
  $launch = @{Save = $c.save; Lua = $lua; Env = $envc; Until = 'natural: done|TEST FAIL'; Timeout = 900}
  if ($Dry) {
    $dir = Join-Path $Out "dry_$name"
    New-Item -ItemType Directory -Force $dir | Out-Null
    Get-ChildItem $dir -Filter 'shot_*' | Remove-Item -Confirm:$false
    $envc.PSTF_SHOT_DIR = $dir; $envc.PSTF_SHOT_EVERY_MS = '5000'
    & "$Forever\tools\launch.ps1" @launch -Close *> $null
  } else {
    & "$Forever\tools\record.ps1" -Out (Join-Path $Out "$name.mp4") -Width 2560 -Fps 60 -Launch $launch
  }
  $code = $LASTEXITCODE
  Copy-Item (Join-Path $Game 'pst_forever\logs\combat.log') (Join-Path $Out "$name.combat.log") -Force
  Copy-Item (Join-Path $Game 'pst_forever\logs\pst_forever.log') (Join-Path $Out "$name.forever.log") -Force
} finally {
  foreach ($f in $keep.Keys) { [IO.File]::WriteAllBytes($f, $keep[$f]) }
  if (Test-Path $autoKeep) {
    if (Test-Path $auto) { Remove-Item $auto -Recurse -Confirm:$false }
    Move-Item $autoKeep $auto
  }
  Write-Host 'natural: Baldur.lua, pst_forever.ini and the auto-save put back'
}
Select-String (Join-Path $Out "$name.forever.log") -Pattern 'natural: |TEST FAIL' | ForEach-Object { ($_.Line -replace '^.*?natural: ', '').Trim() }
exit $code
