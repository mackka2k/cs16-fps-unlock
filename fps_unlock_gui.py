import os
import re
import shutil
import sys
from datetime import datetime
import tkinter as tk
from tkinter import filedialog, messagebox

APP = "CS 1.6 FPS Unlocker (Easy)"
CFG = "config.cfg"
AUTOEXEC = "autoexec.cfg"


def guess_cstrike():
    for base in (os.environ.get("ProgramFiles(x86)"), os.environ.get("ProgramW6432"), os.environ.get("ProgramFiles")):
        if not base:
            continue
        for tail in (r"Steam\steamapps\common\Half-Life\cstrike", r"Steam\steamapps\common\Counter-Strike\cstrike"):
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
    lines.append("// CS 1.6 FPS Unlocker (Easy)\n")
    for k, v in settings.items():
        lines.append(f"{k} {v}\n")
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(lines)


class App:
    def __init__(self, root):
        self.root = root
        root.title(APP)
        root.resizable(False, False)
        root.geometry("560x170")

        self.path_var = tk.StringVar(value=guess_cstrike())
        self.fps_var = tk.StringVar(value="240")

        pad = {"padx": 12, "pady": 8}
        tk.Label(root, text="cstrike folder:", anchor="w").grid(row=0, column=0, sticky="w", **pad)
        tk.Entry(root, textvariable=self.path_var, width=52).grid(row=0, column=1, sticky="we", **pad)
        tk.Button(root, text="Browse...", command=self.browse).grid(row=0, column=2, **pad)

        tk.Label(root, text="FPS:", anchor="w").grid(row=1, column=0, sticky="w", **pad)
        tk.Entry(root, textvariable=self.fps_var, width=10).grid(row=1, column=1, sticky="w", **pad)

        tk.Button(root, text="Unlock", command=self.unlock, width=16, height=2).grid(row=2, column=0, columnspan=3, pady=14)
        root.columnconfigure(1, weight=1)

    def browse(self):
        p = filedialog.askdirectory(title="Select cstrike folder")
        if p:
            self.path_var.set(p)

    def unlock(self):
        try:
            p = self.path_var.get().strip().strip('"').rstrip("\\/")
            if not p or not os.path.isdir(p):
                messagebox.showerror("Error", "Select a valid cstrike folder.")
                return
            try:
                fps = int(self.fps_var.get().strip())
            except ValueError:
                messagebox.showerror("Error", "FPS must be a number.")
                return
            if not (60 <= fps <= 500):
                messagebox.showerror("Error", "FPS must be between 60 and 500.")
                return
            settings = {"fps_max": fps, "fps_override": 1, "developer": 1, "gl_vsync": 0}
            cfg = os.path.join(p, CFG)
            b = backup(cfg)
            write_cfg(cfg, settings)
            write_cfg(os.path.join(p, AUTOEXEC), settings)
            msg = f"Unlocked: fps_max={fps}\nUpdated config.cfg and autoexec.cfg."
            if b:
                msg += f"\nBackup: {os.path.basename(b)}"
            messagebox.showinfo("Done", msg)
        except Exception as e:
            messagebox.showerror("Error", str(e))


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
