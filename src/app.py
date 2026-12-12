import time
import tray
import sys
from src.constants import PAUSE_SECONDS
from src.variables import get_stop_app_event
from src.core import run_check
from typing import Any


def app_loop(icon: Any):
    icon.visible = True
    stop_app = get_stop_app_event()

    while not stop_app.is_set():
        run_check()

        has_stopped = stop_app.wait(timeout=PAUSE_SECONDS)


def run_app():
    tray.initialize(app_loop)
