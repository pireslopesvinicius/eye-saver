import time
import tray
import sys
from constants import PAUSE_SECONDS
from variables import get_app_running
from core import run_check


def initialize():
    tray.initialize()


def run_app():
    initialize()
    while get_app_running():
        run_check()
        time.sleep(PAUSE_SECONDS)

    sys.exit()