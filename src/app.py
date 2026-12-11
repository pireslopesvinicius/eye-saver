import time
import tray
import sys
from constants import PAUSE_SECONDS
from variables import get_stop_app_event
from core import run_check


def initialize():
    tray.initialize()


def run_app():
    initialize()

    stop_app = get_stop_app_event()
    while not stop_app.is_set():
        run_check()

        has_stopped = stop_app.wait(timeout=PAUSE_SECONDS)

        if has_stopped:
            break

    sys.exit()