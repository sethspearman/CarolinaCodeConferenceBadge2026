"""Fake `adafruit_imageload` -- doesn't parse the BMP/PNG, just returns a
placeholder Bitmap+Palette pair so samples that load logo art (CCCLogo)
don't crash. The image itself won't render in the terminal.
"""

import displayio


def load(file_or_filename, *, bitmap=None, palette=None):
    bitmap_cls = bitmap or displayio.Bitmap
    palette_cls = palette or displayio.Palette
    bmp = bitmap_cls(1, 1, 1)
    pal = palette_cls(1)
    pal[0] = 0xFFFFFF
    return bmp, pal
