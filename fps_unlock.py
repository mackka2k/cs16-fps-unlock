#!/usr/bin/env python3
"""CS 1.6 FPS Unlocker (easy config-only version).

Writes fps_max/fps_override/developer/gl_vsync to config.cfg (and optionally autoexec.cfg).
No DLL injection, no C++ build required.
"""
import argparse
import os
import re
import shutil
import sys
from datetime import datetime

CFG = "config.cfg"
AUTOEXEC = "autoexec.cfg"


def guess_cstrike():
    bases = [
        os.environ.get("ProgramFiles(x86)"),
        os.environ.get("ProgramW6432"),
        os.environ.get("ProgramFiles"),
    ]
    for base in bases:
        if not base:
            continue
        for tail in (
            r"Steam\steamapps\common\Half-Life\cstrike",
            r"Steam\steamapps\common\Counter-Strike\cstrike",
        ):
            p = os.path.join(base, tail)
            if os.path.isdir(p):
                return p
    return ""


def backup(path):
    if not os.path.isfile(path):
        return None
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = f"{path}.bak-{ts}"
    shutil.copy2(path, dest)
    return dest


def write_cfg(path, settings):
    lines = []
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
    pat = re.compile(r"^\s*(" + "|".join(re.escape(k) for k in settings) + r")\b", re.I)
    lines = [ln for ln in lines if not pat.match(ln)]
    lines.append("// CS 1.6 FPS Unlocker (easy)\n")
    for k, v in settings.items():
        lines.append(f"{k} {v}\n")
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(lines)


def main():
    ap = argparse.ArgumentParser(description="CS 1.6 FPS Unlocker (config-only, easy)")
    ap.add_argument("--path", help="Path to cstrike folder (auto-detected if omitted)")
    ap.add_argument("--fps", type=int, default=240, help="Target FPS (60-500, default 240)")
    ap.add_argument("--no-autoexec", action="store_true", help="Do not write autoexec.cfg")
    ap.add_argument("--keep-vsync", action="store_true", help="Do not force gl_vsync 0")
    args = ap.parse_args()

    if not (60 <= args.fps <= 500):
        print("Error: --fps must be between 60 and 500", file=sys.stderr)
        return 2

    cstrike = (args.path or guess_cstrike() or "").strip('"').rstrip("\\/")
    if not cstrike or not os.path.isdir(cstrike):
        print("Error: cstrike folder not found. Pass --path \"C:\\...\\Half-Life\\cstrike\"", file=sys.stderr)
        return 2

    settings = {"fps_max": args.fps, "fps_override": 1, "developer": 1}
    if not args.keep_vsync:
        settings["gl_vsync"] = 0

    cfg = os.path.join(cstrike, CFG)
    b = backup(cfg)
    if b:
        print(f"Backup: {b}")
    else:
        print("No existing config.cfg; creating new one.")
    write_cfg(cfg, settings)
    print(f"Updated: {cfg}")

    if not args.no_autoexec:
        auto = os.path.join(cstrike, AUTOEXEC)
        write_cfg(auto, settings)
        print(f"Updated: {auto}")

    print(f"Done. fps_max={args.fps}. Verify in-game console: fps_max, fps_override, gl_vsync")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
