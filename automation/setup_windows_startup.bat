@echo off
REM NITRO 5 Claude Automation - Windows Startup Setup
REM This script creates a Windows Task Scheduler entry to run the automation on system startup

setlocal enabledelayedexpansion

REM Get the directory where this script is located
set "SCRIPT_DIR=%~dp0"
set "PYTHON_SCRIPT=%SCRIPT_DIR%nitro5_claude_automation.py"

REM Check if Python script exists
if not exist "%PYTHON_SCRIPT%" (
    echo Error: nitro5_claude_automation.py not found in %SCRIPT_DIR%
    pause
    exit /b 1
)

REM Check for Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.6+ from https://www.python.org
    pause
    exit /b 1
)

REM Create Task Scheduler entry
echo Creating Windows Task Scheduler entry...
echo This will run the automation pack on every system startup.
echo.

REM Use absolute paths
for /f "delims=" %%i in ('cd') do set "CWD=%%i"
cd /d "%SCRIPT_DIR%"
for /f "delims=" %%i in ('cd') do set "ABS_SCRIPT_DIR=%%i"
cd /d "%CWD%"

set "PYTHON_EXE="
for /f "delims=" %%i in ('where python') do set "PYTHON_EXE=%%i"

if not defined PYTHON_EXE (
    echo Error: Could not find Python executable
    pause
    exit /b 1
)

REM Create the task
schtasks /create /tn "NITRO5_Claude_Automation" /tr "cmd.exe /c cd /d \"%ABS_SCRIPT_DIR%\" && \"%PYTHON_EXE%\" nitro5_claude_automation.py" /sc onlogon /rl highest /f 2>nul

if errorlevel 1 (
    echo.
    echo Note: This script requires administrator privileges.
    echo Please run Command Prompt as Administrator and try again.
    pause
    exit /b 1
)

echo.
echo ============================================
echo SUCCESS! Automation startup configured.
echo ============================================
echo.
echo The NITRO 5 Claude Automation will now run:
echo - On every system startup
echo - With highest privileges (system integration)
echo - Monitoring Chrome and Claude continuously
echo.
echo Task Name: NITRO5_Claude_Automation
echo.
echo To verify it's working:
echo 1. Restart your system
echo 2. Check Task Scheduler: tasksched.msc
echo 3. Look for "NITRO5_Claude_Automation" under Active Tasks
echo.
echo To disable later: schtasks /delete /tn "NITRO5_Claude_Automation" /f
echo.
pause
