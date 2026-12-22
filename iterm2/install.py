#!/usr/bin/env python3
"""Install or update a "Mission Control" iTerm2 Dynamic Profile.

It takes fonts, keys and everything else from your "Default" profile and only
replaces the colours.
"""
import json
import plistlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = Path.home() / "Library/Application Support/iTerm2/DynamicProfiles/mission-control.json"

subprocess.run([sys.executable, HERE.parent / "build.py"], check=True)
profile = {
    "Name": "Mission Control",
    "Guid": "mission-control-theme-profile",  # must never change
    "Dynamic Profile Parent Name": "Default",
    "Use Separate Colors for Light and Dark Mode": True,
    "Use Tab Color": True,
    "Use Tab Color (Light)": True,
    "Use Tab Color (Dark)": True,
    **plistlib.loads((HERE / "Mission Control.itermcolors").read_bytes()),
}
TARGET.parent.mkdir(parents=True, exist_ok=True)
TARGET.write_text(json.dumps({"Profiles": [profile]}, indent=2) + "\n")
print(f"Installed {TARGET}")
