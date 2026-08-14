"""Fake `bitmaptools` module -- pixel-manipulation helpers aren't needed by
the text-only renderer, so every function is a harmless no-op.
"""


def __getattr__(name):
    def _noop(*args, **kwargs):
        return None
    return _noop
