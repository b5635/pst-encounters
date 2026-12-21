@echo off
rem Paint the walkable area of the ambush maps by hand. See research\tools\mapgen\walkpaint.py.
cd /d "%~dp0"
python -I research\tools\mapgen\walkpaint.py %*
if errorlevel 1 pause
