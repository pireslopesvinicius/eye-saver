import sys
from pathlib import Path
from PIL import Image


if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    BASE_DIR = Path(sys._MEIPASS)
else:
    BASE_DIR = Path(__file__).resolve().parent.parent


ICON_PATH = BASE_DIR / "assets" / "icon.png"


PAUSE_SECONDS = 600

# Tray
TRAY_IMG = Image.open(ICON_PATH)
MENU_OPTIONS = {
    'auto': 'Automatic',
    'light': 'Light mode',
    'dark': 'Dark mode',
    'exit': 'Exit'
}
MODES = {
    'auto': 0,
    'manual': 1
}

# App
APP_NAME = 'Eye Saver'
