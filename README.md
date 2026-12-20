# CS 1.6 FPS Unlocker (Easy)

A minimal Windows tool that unlocks Counter-Strike 1.6 FPS by writing the right console settings to `config.cfg` and `autoexec.cfg`.

## Features
- Simple GUI: pick `cstrike` folder, set FPS, click **Unlock**
- Sets `fps_max`, `fps_override 1`, `developer 1`, `gl_vsync 0`
- Auto-detects common Steam install paths
- Creates a timestamped backup of `config.cfg` before editing
- Optional CLI script included

## Requirements
- Windows
- Python 3.9+ (to run from source; tkinter included with standard installer)
- Counter-Strike 1.6 installed

## Run from source
```powershell
# GUI
python fps_unlock_gui.py

# CLI (auto-detect)
python fps_unlock.py --fps 240

# CLI (custom path)
python fps_unlock.py --path "C:\Program Files (x86)\Steam\steamapps\common\Half-Life\cstrike" --fps 144
```

## Build a single EXE (optional)
```powershell
pip install pyinstaller
pyinstaller --noconfirm --clean --onefile --noconsole --name "CS16-FPS-Unlocker" fps_unlock_gui.py
```
The executable will be in `dist/`. Do not commit `dist/` or `build/` (see `.gitignore`); attach binaries to GitHub Releases instead.

## Verify in-game
Open the console and check:
```text
fps_max
fps_override
developer
gl_vsync
```

## Disclaimer
Use only where permitted and in compliance with game/platform rules. Editing game config files is at your own risk; backups are created automatically, but keep your own copies as needed.
