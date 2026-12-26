@echo off
rem Look at every area, place enemies, change creature stats and spells. See research\tools\editor\editor.py.
cd /d "%~dp0"
rem Run under the first interpreter that has everything the editor needs (-I imports):
rem the repo venv, then python on PATH, then the py launcher.
set "CHECK=import numpy, scipy, zstandard, PySide6.QtWidgets; from PIL import Image"
set "PY="
if exist "research\.venv\Scripts\python.exe" (
  "research\.venv\Scripts\python.exe" -I -c "%CHECK%" >nul 2>&1 && set "PY=research\.venv\Scripts\python.exe"
)
if not defined PY (
  python -I -c "%CHECK%" >nul 2>&1 && set "PY=python"
)
if not defined PY (
  py -I -c "%CHECK%" >nul 2>&1 && set "PY=py"
)
if not defined PY (
  echo The editor needs Python with these packages:
  echo   python -m pip install PySide6 numpy scipy zstandard pillow
  pause
  exit /b 1
)
rem pythonw: no console window next to the editor
for /f "delims=" %%P in ('%PY% -I -c "import os, sys; print(os.path.join(os.path.dirname(sys.executable), 'pythonw.exe'))"') do set "PYW=%%P"
start "" "%PYW%" -I research\tools\editor\editor.py
