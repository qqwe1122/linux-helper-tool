#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
chmod +x linux-helper linux-helper-gui
mkdir -p "$HOME/.local/bin"
ln -sf "$PWD/linux-helper" "$HOME/.local/bin/linux-helper"
ln -sf "$PWD/linux-helper-gui" "$HOME/.local/bin/linux-helper-gui"
echo "Installed."
echo "Run GUI: ./linux-helper-gui"
echo "Run CLI: ./linux-helper info"
echo "Optional global run: linux-helper-gui"
