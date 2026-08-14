"""Fake `busio` module -- SPI bus is a no-op placeholder."""


class SPI:
    def __init__(self, clock=None, MOSI=None, MISO=None):
        self.clock = clock
        self.MOSI = MOSI
        self.MISO = MISO

    def deinit(self):
        pass
