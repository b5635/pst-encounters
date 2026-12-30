# Starts the GOG game in a save and drops the party straight into one ambush, then leaves the game open to play.
#   research\tools\force_ambush.ps1 orog
#   research\tools\force_ambush.ps1 bones -Map 9507 -Night -Save 000700082
# Groups: see $codes (modgen.py force_codes). Maps: 9501 9502 9503 9505 9506 9507 9509 9510 (0 = random).
# Uses PST:EE Forever's launch.ps1. "Last save" in Baldur.lua becomes -Save, as with any load.
param([Parameter(Mandatory)][ValidateSet('cutthroats','collectors','hedge','armour','earth','air','xaositects','rats',
        'shadows','ghouls','yuanti','tieflings','bones','hunters','orog','mixed','mercykillers')][string]$Group,
      [int]$Map = 0, [switch]$Night, [string]$Save = '000700082')
$codes = @{cutthroats = 10; collectors = 20; hedge = 30; armour = 31; earth = 32; air = 33; xaositects = 50; rats = 60
           shadows = 80; ghouls = 90; yuanti = 130; tieflings = 140; bones = 150; hunters = 160; orog = 161; mixed = 162; mercykillers = 170}
$lua = Join-Path $env:TEMP 'xq_force_ambush.lua'
$clock = if ($Night) { "C:Eval('DayNight(0)')`n" } else { '' }
$text = "$clock`C:Eval('SetGlobal(`"XQ_FORCEMAP`",`"GLOBAL`",$Map)')`nC:Eval('SetGlobal(`"XQ_FORCE`",`"GLOBAL`",$($codes[$Group]))')`n"
[IO.File]::WriteAllText($lua, $text, (New-Object Text.UTF8Encoding $false))
& 'D:\pst-ee-forever\tools\launch.ps1' -Save $Save -Lua $lua
