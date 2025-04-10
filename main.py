"""Entry point: splash screen, device address check, then the main window.

The original upload did not include a launcher, so this file wires the
existing pieces together (splash_screen -> esp32 -> gui.main).
"""
import tkinter as tk

import gui
from esp32 import ensure_valid_esp32_ip
from splash_screen import show_splash_and_start
from utils import ensure_files_exist


def start():
    ensure_files_exist()
    # The IP prompt in esp32.py needs a Tk root; keep it hidden.
    hidden = tk.Tk()
    hidden.withdraw()
    ip = ensure_valid_esp32_ip()
    hidden.destroy()

    gui.ESP32_IP = f"http://{ip}"  # used by gui.dosya_yukle (/upload)
    gui.main(
        gui.ESP32_IP,
        f"http://{ip}/dosya_listesi",
        f"http://{ip}/dosya_icerik?dosya={{}}",
    )


if __name__ == "__main__":
    show_splash_and_start(start)
