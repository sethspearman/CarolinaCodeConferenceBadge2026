"""GUI implementation of the small part of adafruit_imageload we need.

CircuitPython returns an indexed ``displayio.Bitmap`` and ``Palette``.
pygame does the desktop image decoding, then we convert its pixels back into
those same displayio objects so the normal GUI scene renderer can draw them.
"""

import builtins

import pygame

import displayio


def load(file_or_filename, *, bitmap=None, palette=None):
    bitmap_cls = bitmap or displayio.Bitmap
    palette_cls = palette or displayio.Palette

    # Opening through builtins is intentional: run_gui patches open() so
    # CircuitPython paths such as /img/foo.bmp resolve inside the repo.
    close_after = isinstance(file_or_filename, (str, bytes))
    source = builtins.open(file_or_filename, "rb") if close_after else file_or_filename
    try:
        # The name hint lets pygame choose the decoder even when passed an
        # already-open file instead of the original path.
        name_hint = str(file_or_filename) if close_after else ""
        surface = pygame.image.load(source, name_hint)
    finally:
        if close_after:
            source.close()

    width, height = surface.get_size()
    colors = []
    color_indexes = {}
    indexes = bytearray(width * height)

    for y in range(height):
        row = y * width
        for x in range(width):
            c = surface.get_at((x, y))
            rgb = (c.r << 16) | (c.g << 8) | c.b
            index = color_indexes.get(rgb)
            if index is None:
                index = len(colors)
                if index >= 256:
                    raise ValueError("GUI image loader supports at most 256 colors")
                color_indexes[rgb] = index
                colors.append(rgb)
            indexes[row + x] = index

    result_bitmap = bitmap_cls(width, height, max(1, len(colors)))
    result_bitmap._data[:] = indexes
    result_palette = palette_cls(max(1, len(colors)))
    for index, color in enumerate(colors):
        result_palette[index] = color
    return result_bitmap, result_palette
