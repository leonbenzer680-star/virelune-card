# NITRO 5 Claude Automation - Windows Startup Setup (PowerShell)
# Run as Administrator: Right-click PowerShell > Run as Administrator
# Then: Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
# Then: .\setup_windows_startup.ps1

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
$pythonScript = Join-Path $scriptPath "nitro5_claude_automation.py"
$taskName = "NITRO5_Claude_Automation"

# Check if running as administrator
$isAdmin = ([System.Security.Principal.WindowsIdentity]::GetCurrent() | ForEach-Object { [System.Security.Principal.WindowsPrincipal]$_ }).IsInRole([System.Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "Error: This script must run as Administrator" -ForegroundColor Red
    Write-Host "Please:" -ForegroundColor Yellow
    Write-Host "1. Right-click PowerShell"
    Write-Host "2. Select 'Run as Administrator'"
    Write-Host "3. Run this script again"
    pause
    exit 1
}

# Check if Python script exists
if (-not (Test-Path $pythonScript)) {
    Write-Host "Error: nitro5_claude_automation.py not found at $pythonScript" -ForegroundColor Red
    pause
    exit 1
}

# Check for Python
try {
    $pythonVersion = python --version 2>$null
    Write-Host "Found Python: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "Error: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.6+ from https://www.python.org" -ForegroundColor Yellow
    pause
    exit 1
}

# Get Python executable path
$pythonExe = (Get-Command python).Source

# Get absolute path for script
$absoluteScriptDir = (Resolve-Path $scriptPath).Path
$absoluteScriptPath = Join-Path $absoluteScriptDir "nitro5_claude_automation.py"

Write-Host "Setting up Windows Task Scheduler..." -ForegroundColor Cyan
Write-Host "Script: $absoluteScriptPath" -ForegroundColor Gray
Write-Host "Python: $pythonExe" -ForegroundColor Gray
Write-Host ""

# Create scheduled task
$action = New-ScheduledTaskAction -Execute $pythonExe -Argument "`"$absoluteScriptPath`""
$trigger = New-ScheduledTaskTrigger -AtLogOn
$principal = New-ScheduledTaskPrincipal -UserID "SYSTEM" -RunLevel Highest
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable

# Remove existing task if it exists
if (Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue) {
    Write-Host "Removing existing task..." -ForegroundColor Yellow
    Unregister-ScheduledTask -TaskName $taskName -Confirm:$false
}

# Register new task
try {
    Register-ScheduledTask -TaskName $taskName `
        -Action $action `
        -Trigger $trigger `
        -Principal $principal `
        -Settings $settings `
        -Description "NITRO 5 Claude Automation - Keeps Chrome and Claude running with auto-healing" `
        -Force | Out-Null

    Write-Host ""
    Write-Host "============================================" -ForegroundColor Green
    Write-Host "SUCCESS! Automation startup configured." -ForegroundColor Green
    Write-Host "============================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "The NITRO 5 Claude Automation will now run:" -ForegroundColor Cyan
    Write-Host "- On every system startup" -ForegroundColor Gray
    Write-Host "- With SYSTEM privileges (highest level)" -ForegroundColor Gray
    Write-Host "- Monitoring Chrome and Claude continuously" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Task Name: $taskName" -ForegroundColor Gray
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "1. Restart your system (changes take effect on next login)" -ForegroundColor Gray
    Write-Host "2. Verify in Task Scheduler (Win+R > tasksched.msc)" -ForegroundColor Gray
    Write-Host "3. Look for '$taskName' under Active Tasks" -ForegroundColor Gray
    Write-Host ""
    Write-Host "To disable later:" -ForegroundColor Yellow
    Write-Host "  Unregister-ScheduledTask -TaskName '$taskName' -Confirm:`$false" -ForegroundColor Gray
    Write-Host ""
} catch {
    Write-Host "Error creating scheduled task: $_" -ForegroundColor Red
    pause
    exit 1
}

pause
