"""Fake `fourwire` module -- FourWire display bus is a no-op placeholder."""


class FourWire:
    def __init__(self, spi_bus, *, command=None, chip_select=None,
                 reset=None, baudrate=None, **kw):
        self.spi_bus = spi_bus
        self.command = command
        self.chip_select = chip_select
        self.reset = reset
        self.baudrate = baudrate

    def deinit(self):
        pass
