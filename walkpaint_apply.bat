@echo off
rem Rebuild areas with your painted walk maps: walkpaint_apply.bat AR9501 [AR9504 ...]
rem Rebuilds the areas in E:\pst-mapgen\mod_build, copies the mod files, remakes the maps page, runs check.py.
cd /d "%~dp0"
if "%~1"=="" (
  echo Usage: walkpaint_apply.bat AR9501 [AR9504 ...]
  pause
  exit /b 1
)
python -I research\tools\mapgen\areagen.py %*
if errorlevel 1 goto fail
python -I research\tools\mapgen\modgen.py
if errorlevel 1 goto fail
python -I research\tools\mapgen\pages.py
if errorlevel 1 goto fail
python -I research\tools\check.py
if errorlevel 1 goto fail
echo Done.
pause
exit /b 0
:fail
echo Stopped: the step above failed.
pause
exit /b 1
