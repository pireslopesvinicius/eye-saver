import pystray
import sys
from src.constants import TRAY_IMG, MENU_OPTIONS, APP_NAME, MODES
from src.core import set_light_mode, run_check
from src.variables import set_current_mode, stop_app
from typing import Any
from collections.abc import Callable


def _on_tray_click(icon: Any, query: Any):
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
        stop_app()
        icon.stop()

def initialize(loop: Callable[[Any], None]):
    tray_app = pystray.Icon(APP_NAME, TRAY_IMG, APP_NAME, menu=pystray.Menu(
        pystray.MenuItem(MENU_OPTIONS['auto'], _on_tray_click),
        pystray.MenuItem(MENU_OPTIONS['light'], _on_tray_click),
        pystray.MenuItem(MENU_OPTIONS['dark'], _on_tray_click),
        pystray.MenuItem(MENU_OPTIONS['exit'], _on_tray_click)
    ))
    tray_app.run(setup=loop)