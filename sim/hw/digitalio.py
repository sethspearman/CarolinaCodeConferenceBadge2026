"""Fake `digitalio` module.

Input pins mapped to badge buttons read their state from the keyboard:
  '1' -> SW1 (board.IO1)
  '2' -> SW2 (board.IO2)
  '3' -> SW3 (board.IO43)
  '0' -> BOOT (board.IO0)

A keypress is stretched into a short "held" window so the real sample
code's own edge-detection / debounce logic (which polls .value on a
~20-50ms loop) reliably sees the press.
"""

import time

try:
    import msvcrt
    _HAS_MSVCRT = True
except ImportError:  # pragma: no cover - non-Windows fallback
    _HAS_MSVCRT = False


class Direction:
    INPUT = "INPUT"
    OUTPUT = "OUTPUT"


class Pull:
    UP = "UP"
    DOWN = "DOWN"


_BUTTON_KEYS = {
    "IO1": "1",
    "IO2": "2",
    "IO43": "3",
    "IO0": "0",
}

_press_until = {}
_PRESS_HOLD = 0.15  # seconds a simulated keypress reads as "held"


def _poll_keyboard():
    if not _HAS_MSVCRT:
        return
    try:
        while msvcrt.kbhit():
            raw = msvcrt.getch()
            try:
                ch = raw.decode("utf-8", "ignore")
            except AttributeError:
                ch = raw
            for pin_name, key in _BUTTON_KEYS.items():
                if ch == key:
                    _press_until[pin_name] = time.monotonic() + _PRESS_HOLD
    except OSError:
        pass  # no real console attached (e.g. piped/non-interactive run)


class DigitalInOut:
    def __init__(self, pin):
        self._pin = pin
        self.direction = Direction.INPUT
        self.pull = None
        self._value = True  # idle-high, matches real pull-up wiring

    def switch_to_input(self, pull=None):
        self.direction = Direction.INPUT
        self.pull = pull

    def switch_to_output(self, value=False, drive_mode=None):
        self.direction = Direction.OUTPUT
        self._value = value

    def deinit(self):
        pass

    @property
    def value(self):
        if self.direction == Direction.OUTPUT:
            return self._value
        _poll_keyboard()
        name = getattr(self._pin, "name", None)
        if name in _BUTTON_KEYS:
            until = _press_until.get(name, 0.0)
            return not (time.monotonic() < until)
        return True  # unmapped inputs read idle (never pressed)

    @value.setter
    def value(self, v):
        self._value = bool(v)
