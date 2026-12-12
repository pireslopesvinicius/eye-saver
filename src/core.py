import winreg as wr
import ctypes
from pathlib import Path
from src.constants import MODES
from src.variables import get_current_mode
from src.utils import is_day, is_night

path = r'SOFTWARE\Microsoft\Windows\CurrentVersion\Themes\Personalize'

location = wr.HKEY_CURRENT_USER

HWND_BROADCAST = 0xFFFF
WM_SETTINGCHANGE = 0x001A
SMTO_ABORTIFHUNG = 0x0002

def get_current_light_mode():
    with wr.OpenKeyEx(location, path, 0, wr.KEY_READ) as key:
        value = wr.QueryValueEx(key, 'SystemUsesLightTheme')[0]

        if value == 1:
            return 'light'

    return 'dark'


def set_light_mode(mode: str):
    with wr.OpenKeyEx(location, path, 0, wr.KEY_SET_VALUE) as key:
        value = 1 if mode == 'light' else 0
        wr.SetValueEx(key, 'SystemUsesLightTheme', 0, wr.REG_DWORD, value)
        wr.SetValueEx(key, 'AppsUseLightTheme', 0, wr.REG_DWORD, value)
        update_mode()


def update_mode():
    ctypes.windll.user32.SendMessageTimeoutW(
        HWND_BROADCAST,
        WM_SETTINGCHANGE,
        0,
        "ImmersiveColorSet",
        SMTO_ABORTIFHUNG,
        5000,
        None,
    )


def run_check():
    if get_current_mode() != MODES['auto']:
        return

    current_light_mode = get_current_light_mode()

    if is_day() and current_light_mode != 'light':
        set_light_mode('light')
    elif is_night() and current_light_mode != 'dark':
        set_light_mode('dark')