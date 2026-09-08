# NITRO 5 CLAUDE CHROME AUTOMATION PACK + SELF-INSTALLER
# - Installs itself to a fixed path
# - Sets up full automation pack
# - Heartbeat + twice-daily maintenance
# - Designed around Anthropic bug #83604

import os
import subprocess
import time
from datetime import datetime
import shutil
import sys
import threading

VERSION = "1.0.0"
INSTALL_DIR = os.path.expanduser(r"~\ClaudeAutomation")
SCRIPT_NAME = "nitro5_claude_automation.py"
VERSION_FILE = os.path.join(INSTALL_DIR, "version.txt")
INSTALLED_SCRIPT = os.path.join(INSTALL_DIR, SCRIPT_NAME)

# ---------- SELF-INSTALLER ----------

def self_install():
    os.makedirs(INSTALL_DIR, exist_ok=True)

    # Copy this script to INSTALL_DIR
    current_script = os.path.abspath(sys.argv[0])
    if current_script != INSTALLED_SCRIPT:
        shutil.copy2(current_script, INSTALLED_SCRIPT)

    # Write version
    with open(VERSION_FILE, "w") as f:
        f.write(VERSION)

def check_for_update():
    try:
        if os.path.exists(VERSION_FILE):
            with open(VERSION_FILE, "r") as f:
                stored_version = f.read().strip()
            if stored_version != VERSION:
                os.execv(INSTALLED_SCRIPT, ["python", INSTALLED_SCRIPT])
    except:
        pass

# ---------- UTILITIES ----------

def kill_process(name):
    try:
        subprocess.run(["taskkill", "/F", "/IM", name], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except:
        pass

def start_process(path):
    if os.path.exists(path):
        subprocess.Popen([path])

def restart_chrome():
    kill_process("chrome.exe")
    time.sleep(3)

    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
    ]
    for p in chrome_paths:
        if os.path.exists(p):
            subprocess.Popen([p])
            break

def restart_claude_desktop():
    kill_process("Claude Desktop Helper.exe")
    kill_process("Claude Background Process.exe")

    claude_path = os.path.expanduser(r"~\AppData\Local\Programs\Claude\Claude.exe")
    start_process(claude_path)

def heal_environment():
    restart_claude_desktop()
    time.sleep(2)
    restart_chrome()

# ---------- HEARTBEAT MONITOR ----------

def heartbeat_check():
    while True:
        check_for_update()

        tl = subprocess.run(["tasklist"], capture_output=True, text=True).stdout
        chrome_running = "chrome.exe" in tl
        claude_running = "Claude Desktop Helper.exe" in tl

        if not chrome_running or not claude_running:
            heal_environment()

        time.sleep(600)  # 10 minutes

# ---------- TWICE DAILY MAINTENANCE ----------

def twice_daily_maintenance():
    while True:
        check_for_update()

        now = datetime.now()
        if now.hour in [8, 20] and now.minute == 0:
            heal_environment()
            time.sleep(60)

        time.sleep(30)

# ---------- MAIN ----------

if __name__ == "__main__":
    self_install()

    threading.Thread(target=heartbeat_check, daemon=True).start()
    threading.Thread(target=twice_daily_maintenance, daemon=True).start()

    while True:
        time.sleep(1)
