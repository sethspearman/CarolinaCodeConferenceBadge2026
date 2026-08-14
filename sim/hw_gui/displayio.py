"""GUI `displayio` -- unlike the terminal stub, Bitmap/Palette actually
store real pixel data so the pygame renderer can rasterize the screen
accurately (needed for WiFiScanner's bitmaptools.fill_region bar graphs).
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
        self._data = bytearray(width * height)

    def _index(self, x, y):
        return y * self.width + x

    def __setitem__(self, key, value):
        if isinstance(key, tuple):
            x, y = key
            self._data[self._index(x, y)] = value & 0xFF
        else:
            self._data[key] = value & 0xFF

    def __getitem__(self, key):
        if isinstance(key, tuple):
            x, y = key
            return self._data[self._index(x, y)]
        return self._data[key]

    def fill(self, value):
        v = value & 0xFF
        for i in range(len(self._data)):
            self._data[i] = v


class Palette:
    def __init__(self, n):
        self._colors = [0] * n
        self._transparent = [False] * n

    def __setitem__(self, i, v):
        self._colors[i] = v

    def __getitem__(self, i):
        return self._colors[i]

    def __len__(self):
        return len(self._colors)

    def make_transparent(self, i):
        self._transparent[i] = True

    def make_opaque(self, i):
        self._transparent[i] = False

    def is_transparent(self, i):
        return self._transparent[i] if i < len(self._transparent) else False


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
