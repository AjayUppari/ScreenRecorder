@echo off
echo Starting Screen Recorder...

REM Try python command first
python --version >nul 2>&1
if not errorlevel 1 (
    python main.py
    goto :end
)

REM Try py command (Windows Python Launcher)
py --version >nul 2>&1
if not errorlevel 1 (
    py main.py
    goto :end
)

REM Python not found
echo ERROR: Python is not installed or not in PATH
echo Please run install_and_run.bat first or see SETUP_GUIDE.md
pause
exit /b 1

:end
pause
