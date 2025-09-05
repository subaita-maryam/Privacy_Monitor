# Privacy Monitor

**Privacy Monitor** is a Python tool that alerts you when unknown applications attempt to access your webcam or microphone on Linux. It also logs suspicious activity for review, helping you protect your privacy from unauthorized monitoring.

---

## Features

- Monitors webcam and microphone usage in real-time.
- Sends desktop popup notifications when an unknown app accesses your devices.
- Logs suspicious activity in a log file (`privacy_log.txt`).
- Trusted applications (like Zoom, Google Meet, WhatsApp Desktop) are ignored to prevent false alerts.

---

## Trusted Apps

The tool includes a predefined list of trusted apps, including:

- Video/audio conferencing: Zoom, Microsoft Teams, Skype
- Browsers: Google Chrome, Firefox, Chromium (for web-based apps)
- Social/messaging apps: WhatsApp, Messenger, IMO, Viber, Telegram, Discord etc.
- Webcam apps: Cheese, OBS Studio

You can customize this list inside `privacy_monitor.py`.

---

## Installation

1. Clone the repository or download the project files.
2. Make sure you have Python 3 installed.
3. Install required system packages for notifications:

---

sudo apt update
sudo apt install python3-gi gir1.2-notify-0.7 python3-cairo

---

### Usage

Open a terminal and navigate to the project folder:

cd ~/SecurityTool/PrivacyMonitor


Run the script:

python3 privacy_monitor.py


You will receive popup alerts when an unknown app uses your microphone or webcam.

Suspicious activity is logged in privacy_log.txt.

-----

### Notes

Avoid adding the venv folder or real log files to GitHub.

Only share scripts and optionally a sample log.

This tool is designed only for Linux systems.

## Author

Subaita Maryam  
GitHub: [subaita-maryam](https://github.com/subaita-maryam)  
LinkedIn: [Subaita Maryam](https://www.linkedin.com/in/subaita-maryam-35607b241)
