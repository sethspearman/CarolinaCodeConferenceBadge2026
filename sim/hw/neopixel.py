"""Fake `neopixel` module -- renders the 5-pixel strip as colored blocks
in the terminal via _term.py.
"""

import _term


class NeoPixel:
    def __init__(self, pin, n, *, brightness=1.0, auto_write=True,
                 pixel_order=None):
        self.n = n
        self.brightness = brightness
        self.auto_write = auto_write
        self._buf = [(0, 0, 0)] * n

    def __len__(self):
        return self.n

    def __setitem__(self, index, color):
        self._buf[index] = tuple(color)
        if self.auto_write:
            self.show()

    def __getitem__(self, index):
        return self._buf[index]

    def fill(self, color):
        self._buf = [tuple(color)] * self.n
        if self.auto_write:
            self.show()

    def show(self):
        b = self.brightness
        scaled = [tuple(int(c * b) for c in rgb) for rgb in self._buf]
        _term.set_leds(scaled)

    def deinit(self):
        pass
