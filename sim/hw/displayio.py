"""Fake `displayio` module.

No real pixel buffer is maintained -- the terminal renderer (see
adafruit_st7735r.py) only cares about Label text/color, so Bitmap/
Palette/TileGrid just need to exist and hold their constructor args.
"""


def release_displays():
    pass


class Group:
    def __init__(self, *, x=0, y=0, scale=1, hidden=False):
        self.contents = []
        self.x = x
        self.y = y
        self.scale = scale
        self.hidden = hidden

    def append(self, item):
        self.contents.append(item)

    def insert(self, index, item):
        self.contents.insert(index, item)

    def remove(self, item):
        self.contents.remove(item)

    def pop(self, index=-1):
        return self.contents.pop(index)

    def __len__(self):
        return len(self.contents)

    def __iter__(self):
        return iter(self.contents)

    def __getitem__(self, i):
        return self.contents[i]


class Bitmap:
    def __init__(self, width, height, value_count):
        self.width = width
        self.height = height
        self.value_count = value_count
        self._data = {}

    def __setitem__(self, key, value):
        self._data[key] = value

    def __getitem__(self, key):
        return self._data.get(key, 0)

    def fill(self, value):
        self._data.clear()


class Palette:
    def __init__(self, n):
        self._colors = [0] * n

    def __setitem__(self, i, v):
        self._colors[i] = v

    def __getitem__(self, i):
        return self._colors[i]

    def __len__(self):
        return len(self._colors)

    def make_transparent(self, i):
        pass

    def make_opaque(self, i):
        pass


class TileGrid:
    def __init__(self, bitmap, *, pixel_shader=None, x=0, y=0, width=1,
                 height=1, tile_width=None, tile_height=None, **kw):
        self.bitmap = bitmap
        self.pixel_shader = pixel_shader
        self.x = x
        self.y = y
        self.width = width
        self.height = height


class OnDiskBitmap:
    def __init__(self, file):
        self.width = 1
        self.height = 1
        self.pixel_shader = Palette(1)
