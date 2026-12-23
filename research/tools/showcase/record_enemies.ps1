# Records the ambushes of the "new enemies" Short in the GOG game with PST:EE Forever's recorder (that repo is only
# read). One game start per clip. Turn-based, a normal save, nobody's HP or level touched. Baldur.lua and
# pst_forever.ini are put back afterwards, byte for byte. Nothing is saved in game.
#   research\tools\showcase\record_enemies.ps1 -Clip orog [-Night] [-Dry]     -Night = the clock at midnight, -Dry = shots, no video
# Then: python -I research/tools/showcase/make_enemies.py [--preview]
param([Parameter(Mandatory)][ValidateSet('bones','orog','earth','air','armour','hunters','tiefling','xaos','yuan','ghouls','rats')][string]$Clip,
      [switch]$Dry, [switch]$Night, [double]$Zoom = 0.42, [int]$Secs = 34,
      [string]$Save = '000700082', [string]$Out = 'E:\pst-mapgen\rec\enemies', [string]$Forever = 'D:\pst-ee-forever',
      [string]$Game = 'C:\GOG Games\Planescape Torment - Enhanced Edition',
      [string]$Docs = (Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Planescape Torment - Enhanced Edition'))
$ErrorActionPreference = 'Stop'
if (Get-Process Torment -ErrorAction SilentlyContinue) { Write-Host 'enemies: the game is running, close it first'; exit 2 }
New-Item -ItemType Directory -Force $Out | Out-Null
# XQ_FORCE code and the map it looks good on (modgen.py prints the codes)
$pick = @{bones = 150, 9507; yuan = 130, 9505; orog = 161, 9501; earth = 32, 9509; air = 33, 9506; armour = 31, 9502
          hunters = 162, 9503; tiefling = 140, 9510; xaos = 50, 9503; ghouls = 90, 9501; rats = 60, 9509}[$Clip]
$Name = if ($Night) { "${Clip}_night" } else { $Clip }
$lua = Join-Path $Out "$Name.lua"
$z = $Zoom.ToString([Globalization.CultureInfo]::InvariantCulture)
$text = "CLIP = {id = '$Clip', force = $($pick[0]), map = $($pick[1]), zoom = $z, secs = $Secs, night = $(if ($Night) { 'true' } else { 'false' })}`n" +
        [IO.File]::ReadAllText("$Forever\tools\showcase\bg3_lib.lua") + "`n" +
        [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'enemies_clip.lua'))
[IO.File]::WriteAllText($lua, $text, (New-Object Text.UTF8Encoding $false))
$keep = @{}
foreach ($f in (Join-Path $Docs 'Baldur.lua'), (Join-Path $Game 'pst_forever\pst_forever.ini')) { $keep[$f] = [IO.File]::ReadAllBytes($f) }
$code = 1
try {
  $b = Join-Path $Docs 'Baldur.lua'
  $t = [IO.File]::ReadAllText($b) -replace "('Volume Music',')\d+", '${1}0'
  [IO.File]::WriteAllText($b, $t, (New-Object Text.UTF8Encoding $false))
  # the attack die panel is off while recording, like Forever's own Shorts
  $i = Join-Path $Game 'pst_forever\pst_forever.ini'
  $t = [IO.File]::ReadAllText($i) -replace '(?m)^(dice_panel)=1', '$1=0'
  [IO.File]::WriteAllText($i, $t, (New-Object Text.UTF8Encoding $false))
  Add-Type -AssemblyName System.Windows.Forms
  $scr = [Windows.Forms.Screen]::PrimaryScreen.Bounds
  [Windows.Forms.Cursor]::Position = New-Object Drawing.Point(($scr.Width * 0.95), ($scr.Height * 0.7))
  $envc = @{PSTF_TEST_TICK = '1'; PSTF_TBC_AUTOPARTY = '1'}
  $launch = @{Save = $Save; Lua = $lua; Env = $envc; Until = 'enemies: done|TEST FAIL'; Timeout = 300}
  if ($Dry) {
    $dir = Join-Path $Out "dry_$Name"
    New-Item -ItemType Directory -Force $dir | Out-Null
    Get-ChildItem $dir -Filter 'shot_*' | Remove-Item -Confirm:$false
    $envc.PSTF_SHOT_DIR = $dir; $envc.PSTF_SHOT_EVERY_MS = '1500'
    & "$Forever\tools\launch.ps1" @launch -Close
  } else {
    & "$Forever\tools\record.ps1" -Out (Join-Path $Out "$Name.mp4") -Width 2560 -Fps 60 -Launch $launch
  }
  $code = $LASTEXITCODE
} finally {
  foreach ($f in $keep.Keys) { [IO.File]::WriteAllBytes($f, $keep[$f]) }
  Write-Host 'enemies: Baldur.lua and pst_forever.ini put back'
}
exit $code
