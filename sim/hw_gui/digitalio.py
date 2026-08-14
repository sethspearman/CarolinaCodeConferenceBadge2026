"""GUI `digitalio` -- input pins mapped to badge buttons read their state
from _buttons.pressed, which _gui.py's event pump updates from real mouse
clicks on the badge artwork and/or keyboard 1/2/3/0.
"""

import _buttons
import _gui


class Direction:
    INPUT = "INPUT"
    OUTPUT = "OUTPUT"


class Pull:
    UP = "UP"
    DOWN = "DOWN"


class DigitalInOut:
    def __init__(self, pin):
        self._pin = pin
        self.direction = Direction.INPUT
        self.pull = None
        self._value = True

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
        _gui.pump_events()
        name = getattr(self._pin, "name", None)
        if name in _buttons.pressed:
            return not _buttons.pressed[name]  # idle-high, False while pressed
        return True

    @value.setter
    def value(self, v):
        self._value = bool(v)
