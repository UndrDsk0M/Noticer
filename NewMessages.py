import subprocess
import sys
import os

# Activate venv and run both scripts
venv_activate = ".venv/bin/python3.13"

# Run telegram script
print("Running telegram.py...")
subprocess.run(f"{venv_activate} Telegram/telegram.py", shell=True)

# Run whatsapp script
print("Running whatsapp.py...")
subprocess.run(f"{venv_activate} Whatsapp/whatsapp.py", shell=True)