#!/bin/sh
# Build the extension and install or update it in VS Code.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
python3 "$root/build.py"
code --install-extension "$root/dist/mission-control-theme.vsix" --force "$@"
echo "Run 'Developer: Reload Window', then pick Mission Control Light or Dark."
