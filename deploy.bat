@echo off
setlocal
cd /d D:\pst-encounters
echo Checking the repo (research\tools\check.py)...
python -I research\tools\check.py
if errorlevel 1 (
  echo Checks failed, not deploying.
  pause
  exit /b 1
)
rem Deploys to D:\pst-encounters\sandbox\pstee and the GOG install (component 4 by default).
rem Pass through extra arguments, e.g.:  deploy.bat -Component 1
rem                                     deploy.bat -Game "D:\pst-encounters\sandbox\pstee" -Remove
powershell -NoProfile -ExecutionPolicy Bypass -File research\tools\deploy.ps1 %*
if errorlevel 1 (
  echo Deploy failed.
  pause
  exit /b 1
)
pause