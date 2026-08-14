"""Fake `wifi` module.

Internet connections still fail cleanly. AP state and a few fictional nearby
BadgeHello networks are supplied so badge-discovery samples can be exercised.
"""


class _Network:
    def __init__(self, ssid, rssi, channel=6):
        self.ssid = ssid
        self.rssi = rssi
        self.channel = channel
        self.authmode = ()
        self.bssid = bytes([0xCC, 0xC2, 0x60, channel, (-rssi) & 0xFF, 0x01])


class _Radio:
    enabled = True
    connected = False

    def __init__(self):
        self.ap_active = False
        self.ap_ssid = None

    def connect(self, ssid, password=None, **kw):
        raise ConnectionError("Badge simulator: no real WiFi radio available")

    def start_ap(self, ssid, password=b"", **kw):
        self.ap_ssid = ssid.decode() if isinstance(ssid, bytes) else ssid
        self.ap_active = True

    def stop_ap(self):
        self.ap_active = False
        self.ap_ssid = None

    def start_scanning_networks(self, **kw):
        networks = (
            _Network("CCC26|ADA LOVELACE", -43, 6),
            _Network("CCC26|GRACE HOPPER", -57, 6),
            _Network("CCC26|ALAN TURING", -71, 6),
        )
        return iter(networks)

    def stop_scanning_networks(self):
        pass

    @property
    def mac_address(self):
        return bytes([0xDE, 0xAD, 0xBE, 0xEF, 0x00, 0x01])

    @property
    def ipv4_address(self):
        return None


radio = _Radio()
