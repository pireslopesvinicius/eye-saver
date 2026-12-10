from constants import MODES

# Variables
_current_mode = MODES['auto']
_app_running = True


# Setters and getters
def get_current_mode():
    return _current_mode


def set_current_mode(mode):
    if mode not in MODES.values():
        raise Exception(f'Tried to set a unexisting mode: {mode}!')
    
    _current_mode = mode

def get_app_running():
    return _app_running

def stop_app():
    _app_running = False