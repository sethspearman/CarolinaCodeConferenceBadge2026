"""Fake `microcontroller` module -- .nvm is backed by a small local file so
the Launcher's "remember my last pick" behavior survives between runs of
the simulator, just like real flash NVM survives a reset.
"""

import atexit
import os

_STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_nvm.bin")


def _load():
    try:
        with open(_STATE_FILE, "rb") as f:
            data = f.read(256)
            if len(data) == 256:
                return bytearray(data)
    except OSError:
        pass
    return bytearray(b"\xff" * 256)


nvm = _load()


def _save():
    try:
        with open(_STATE_FILE, "wb") as f:
            f.write(bytes(nvm))
    except OSError:
        pass


atexit.register(_save)
