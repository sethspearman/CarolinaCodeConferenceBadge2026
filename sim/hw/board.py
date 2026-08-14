"""Fake `board` module -- badge GPIO pins as opaque named sentinels.

Real pin map lives in AGENTS.md / README.md at the repo root.
"""


class _Pin:
    __slots__ = ("name",)

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return "board.%s" % self.name


IO0 = _Pin("IO0")    # BOOT button
IO1 = _Pin("IO1")    # SW1
IO2 = _Pin("IO2")    # SW2
IO4 = _Pin("IO4")    # NeoPixel data
IO5 = _Pin("IO5")    # Backlight
IO6 = _Pin("IO6")    # LCD D/C
IO7 = _Pin("IO7")    # LCD Reset
IO9 = _Pin("IO9")    # Font chip CS
IO10 = _Pin("IO10")  # LCD CS
IO11 = _Pin("IO11")  # SPI MOSI
IO12 = _Pin("IO12")  # SPI SCK
IO43 = _Pin("IO43")  # SW3
IO44 = _Pin("IO44")  # Font chip MISO
LED = _Pin("LED")
