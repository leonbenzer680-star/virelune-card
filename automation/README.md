# NITRO 5 Claude Chrome Automation Pack

Universal automation system that keeps Google Chrome and Claude Desktop always running, synced, and self-healing.

## Features

- **Continuous Heartbeat Monitor**: Checks every 10 minutes to ensure Chrome and Claude are running
- **Self-Healing**: Automatically restarts processes if they crash or disconnect
- **Twice-Daily Maintenance**: Full system refresh at 8 AM and 8 PM
- **Auto-Update**: Detects version changes and upgrades automatically
- **Self-Installing**: Copies itself to a fixed installation directory for persistence
- **Zero Configuration**: Works out of the box

## Installation

### Windows

1. Run the script with Python:
```bash
python nitro5_claude_automation.py
```

2. The script will automatically:
   - Install itself to `~\ClaudeAutomation`
   - Start heartbeat monitoring
   - Enable twice-daily maintenance
   - Begin continuous operation

### Automatic Startup (Optional)

To run on system startup, add a shortcut to:
- **Startup Folder**: `C:\Users\[YourUsername]\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup`
- **Task Scheduler**: Create a task to run `python [path-to-script]` on login

## How It Works

### Heartbeat Monitor (Every 10 minutes)
- Checks if Chrome and Claude Desktop are running
- If either process is missing, triggers automatic healing

### Twice-Daily Maintenance (8 AM & 8 PM)
- Full restart of Claude Desktop and Chrome
- Ensures fresh sync and optimal performance
- Maintains system stability

### Self-Healing
- Gracefully kills and restarts processes
- 2-second wait between restarts for clean shutdown
- Automatic Chrome path detection

## System Requirements

- Windows 10/11
- Python 3.6+
- Google Chrome installed
- Claude Desktop application installed

## File Structure

```
automation/
├── nitro5_claude_automation.py    # Main automation script
└── README.md                      # This file
```

## Troubleshooting

**Script doesn't start?**
- Verify Python is installed: `python --version`
- Check file permissions
- Run with administrator privileges if needed

**Chrome not detected?**
- Verify Chrome is installed at standard locations
- Check both 32-bit and 64-bit paths are accessible

**Claude not restarting?**
- Verify Claude Desktop path is correct
- Check Windows Task Manager for hung processes

## Version

Current: 1.0.0

Version checking is automatic. Updates are deployed by copying a new script version to the source location.

## Notes

- Processes are monitored via Windows Task List
- Script runs as a background daemon with low resource usage
- Safe to leave running 24/7
- Designed to handle Anthropic bug #83604 gracefully
