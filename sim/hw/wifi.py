"""Fake `wifi` module -- no real radio. Connect attempts fail cleanly so
samples that already handle connection errors (Weather) show their real
designed error screen instead of crashing the simulator.
"""


class _Radio:
    enabled = True
    connected = False

    def connect(self, ssid, password=None, **kw):
        raise ConnectionError("Badge simulator: no real WiFi radio available")

    def start_scanning_networks(self, **kw):
        return iter(())

    def stop_scanning_networks(self):
        pass

    @property
    def mac_address(self):
        return bytes([0xDE, 0xAD, 0xBE, 0xEF, 0x00, 0x01])

    @property
    def ipv4_address(self):
        return None


radio = _Radio()
