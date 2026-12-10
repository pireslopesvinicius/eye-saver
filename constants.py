import os
from PIL import Image

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ICON_PATH = os.path.join(BASE_DIR, "icon.png")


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
