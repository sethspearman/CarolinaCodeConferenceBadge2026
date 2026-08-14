"""GUI `bitmaptools` -- real fill_region (used by WiFiScanner's bar
graphs); everything else is a harmless no-op.
"""


def fill_region(bitmap, x1, y1, x2, y2, value):
    for yy in range(y1, y2):
        for xx in range(x1, x2):
            bitmap[xx, yy] = value


def __getattr__(name):
    def _noop(*args, **kwargs):
        return None
    return _noop
