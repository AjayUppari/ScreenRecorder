@echo off
echo ========================================
echo    Screen Recorder Setup and Launch
echo ========================================
echo.

REM Check if Python is installed (try python first)
python --version >nul 2>&1
if not errorlevel 1 (
    set PYTHON_CMD=python
    goto :python_found
)

REM Try py command (Windows Python Launcher)
py --version >nul 2>&1
if not errorlevel 1 (
    set PYTHON_CMD=py
    goto :python_found
)

REM Python not found
echo ERROR: Python is not installed or not in PATH
echo.
echo Please follow these steps:
echo 1. Go to https://python.org/downloads/
echo 2. Download Python 3.8 or higher
echo 3. During installation, CHECK "Add Python to PATH"
echo 4. Restart your computer after installation
echo 5. Run this script again
echo.
echo For detailed instructions, see SETUP_GUIDE.md
pause
exit /b 1

:python_found
echo Python found: %PYTHON_CMD%
%PYTHON_CMD% --version
echo.

echo Installing dependencies...
%PYTHON_CMD% -m pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo.
    echo Possible solutions:
    echo 1. Check your internet connection
    echo 2. Run as Administrator
    echo 3. Update pip: %PYTHON_CMD% -m pip install --upgrade pip
    echo 4. See SETUP_GUIDE.md for manual installation
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Dependencies installed successfully!
echo ========================================
echo.
echo Starting Screen Recorder...
echo.

%PYTHON_CMD% main.py

if errorlevel 1 (
    echo.
    echo ERROR: Failed to start the application
    echo Please check the error messages above
    echo See SETUP_GUIDE.md for troubleshooting help
    pause
    exit /b 1
)

echo.
echo Application closed normally.
pause
