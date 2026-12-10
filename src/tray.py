import pystray
import sys
from PIL import Image
from constants import TRAY_IMG, MENU_OPTIONS, APP_NAME, MODES
from core import set_light_mode, run_check
from variables import set_current_mode, stop_app


def _on_tray_click(icon, query):
    if str(query) == MENU_OPTIONS['auto']:
        set_current_mode(MODES['auto'])
        run_check()
    elif str(query) == MENU_OPTIONS['light']:
        set_light_mode('light')
        set_current_mode(MODES['manual'])
    elif str(query) == MENU_OPTIONS['dark']:
        set_light_mode('dark')
        set_current_mode(MODES['manual'])
    elif str(query) == MENU_OPTIONS['exit']:
        icon.stop()
        stop_app()


def initialize():
    tray_app = pystray.Icon(APP_NAME, TRAY_IMG, APP_NAME, menu=pystray.Menu(
        pystray.MenuItem(MENU_OPTIONS['auto'], _on_tray_click),
        pystray.MenuItem(MENU_OPTIONS['light'], _on_tray_click),
        pystray.MenuItem(MENU_OPTIONS['dark'], _on_tray_click),
        pystray.MenuItem(MENU_OPTIONS['exit'], _on_tray_click)
    ))
    tray_app.run()