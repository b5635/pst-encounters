@echo off
rem Paint the walkable area of the ambush maps by hand. See research\tools\mapgen\walkpaint.py.
cd /d "%~dp0"
rem Run under the first interpreter that passes a full check (-I imports + a real Tk window):
rem the repo venv, then python on PATH, then the py launcher. Fall back to python if none pass.
set "CHECK=import tkinter, numpy, scipy; from PIL import Image, ImageTk; tkinter.Tk().destroy()"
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
if not defined PY set "PY=python"
echo Interpreter: %PY%
"%PY%" -I research\tools\mapgen\walkpaint.py %*
if errorlevel 1 pause