"""Fake `adafruit_requests` module -- network isn't simulated; any request
raises so the caller's own error handling (Weather has a designed error
screen for this) takes over instead of crashing the simulator.
"""


class Session:
    def __init__(self, pool, ssl_context=None):
        self.pool = pool

    def get(self, url, **kw):
        raise RuntimeError("Badge simulator: network requests aren't supported")

    def post(self, url, **kw):
        raise RuntimeError("Badge simulator: network requests aren't supported")
