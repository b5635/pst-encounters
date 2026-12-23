#!/bin/bash
# one game start per clip, one after the other (one game at a time): record_all.sh orog bones:night ...
cd "$(dirname "$0")"
for a in "$@"; do
  c=${a%%:*}; n=$c; o=()
  if [ "$a" != "$c" ]; then n=${c}_night; o=(-Night); fi
  powershell -NoProfile -ExecutionPolicy Bypass -File record_enemies.ps1 -Clip $c "${o[@]}" 2>&1 | grep -E "TEST FAIL|launch: [^p]|record: .*MB|CRASH|cannot|Error"
  grep -E "lua note: enemies: title" E:/pst-mapgen/rec/enemies/$n.events.txt | cut -c1-200
done
