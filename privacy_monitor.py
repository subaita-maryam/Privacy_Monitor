import os
import time
import subprocess
from datetime import datetime
import pyudev

# ===== Trusted apps list =====
TRUSTED_APPS = [
    # Video conferencing / meetings
    "zoom",
    "teams",
    "skype",
    "google-chrome",
    "firefox",
    "microsoft",
    "chromium",

    # Social / messaging apps
    "slack",
    "discord",
    "messenger",
    "whatsapp-desktop",
    "imo",
    "facebook",
    "instagram",
    "tiktok",
    "linkedin",
    "twitter",
    "wechat",
    "therads",
    "viber",
    "telegram",
    "snapchat",

    # Webcam / streaming apps
    "cheese",
    "guvcview",
    "obs"
]

# ===== Log file path =====
LOG_FILE = "privacy_log.txt"

# ===== Function to write log =====
def log_event(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f:
        f.write(f"{timestamp} - {message}\n")

# ===== Show popup =====
def show_notification(message):
    os.system(f'notify-send "Privacy Monitor" "{message}"')
    log_event(message)

# ===== Check microphone usage =====
def check_microphone():
    try:
        output = subprocess.check_output(["pactl", "list", "source-outputs"], text=True)
        if output.strip():
            pid_lines = [line for line in output.splitlines() if "application.process.id" in line]
            for line in pid_lines:
                pid = line.split('"')[-2]
                if pid.isdigit():
                    try:
                        proc_name = subprocess.check_output(["ps", "-p", pid, "-o", "comm="], text=True).strip()
                        if proc_name.lower() not in TRUSTED_APPS:
                            show_notification(f"WARNING: Unknown app ({proc_name}) is using Microphone!")
                    except:
                        pass
    except subprocess.CalledProcessError:
        pass

# ===== Check webcam usage =====
def check_webcam():
    try:
        output = subprocess.check_output(["lsof", "/dev/video0"], text=True)
        for line in output.splitlines()[1:]:
            proc_name = line.split()[0]
            if proc_name.lower() not in TRUSTED_APPS:
                show_notification(f"WARNING: Unknown app ({proc_name}) is using Webcam!")
    except subprocess.CalledProcessError:
        # No app using webcam
        pass

# ===== Main loop =====
if __name__ == "__main__":
    show_notification("Privacy Monitor Started!")
    while True:
        check_microphone()
        check_webcam()
        time.sleep(5)  # Check every 5 seconds

