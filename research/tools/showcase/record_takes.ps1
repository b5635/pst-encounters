# Records several fights one after the other and says which are usable.   Guide: research/howto/videos.md
#   powershell -NoProfile -ExecutionPolicy Bypass -File research\tools\showcase\record_takes.ps1 -Clips duo_a,duo_b [-Take 2] [-Dry]
# Takes 2 to 5 minutes a fight and uses the screen the whole time: run it in the background.
param([Parameter(Mandatory)][string[]]$Clips, [int]$Take = 1, [switch]$Dry)
$Clips = $Clips -split ','  # -File hands "a,b" over as one word
if (Get-Process Torment -ErrorAction SilentlyContinue) { Write-Host 'takes: Torment is running. Ask the owner before closing it.'; exit 2 }
foreach ($c in $Clips) {
  if (-not $Dry -and (Test-Path "E:\pst-mapgen\rec\natural\${c}_$Take.mp4")) { Write-Host "takes: ${c}_$Take is there already, use another -Take"; exit 2 }
}
foreach ($c in $Clips) {
  Write-Host "takes: $c, take $Take"
  & (Join-Path $PSScriptRoot 'record_natural.ps1') -Clip $c -Take $Take -Dry:$Dry *> "E:\pst-mapgen\rec\natural\${c}_$Take.record.txt"
}
python -I (Join-Path $PSScriptRoot 'short.py') review @($Clips | ForEach-Object { "${_}_$Take" })
