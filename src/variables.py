import threading
from src.constants import MODES

# Variables
_current_mode = MODES['auto']
_stop_app_event = threading.Event()


# Setters and getters
def get_current_mode():
    return _current_mode


def set_current_mode(mode: str):
    global _current_mode
    
    if mode not in MODES.values():
        raise Exception(f'Tried to set a unexisting mode: {mode}!')
    
    _current_mode = mode

def get_stop_app_event():
    return _stop_app_event

def stop_app():
    _stop_app_event.set()