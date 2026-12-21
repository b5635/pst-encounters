@echo off
rem Rebuild areas with your painted walk maps: walkpaint_apply.bat AR9501 [AR9504 ...]
rem Rebuilds the areas in E:\pst-mapgen\mod_build, copies the mod files, remakes the maps page, runs check.py.
cd /d "%~dp0"
if "%~1"=="" (
  echo Usage: walkpaint_apply.bat AR9501 [AR9504 ...]
  pause
  exit /b 1
)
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
"%PY%" -I research\tools\mapgen\areagen.py %*
if errorlevel 1 goto fail
"%PY%" -I research\tools\mapgen\modgen.py
if errorlevel 1 goto fail
"%PY%" -I research\tools\mapgen\pages.py
if errorlevel 1 goto fail
"%PY%" -I research\tools\check.py
if errorlevel 1 goto fail
echo Done.
pause
exit /b 0
:fail
echo Stopped: the step above failed.
pause
exit /b 1