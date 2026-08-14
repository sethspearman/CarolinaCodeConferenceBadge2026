"""Fake `adafruit_st7735r` module.

Doesn't render real pixels -- walks the assigned root_group looking for
anything duck-typed like a Label (has a .text attribute) and prints its
text (tinted with its .color) to the terminal via _term.py. Decorative
Bitmaps/TileGrids (backgrounds, dividers, LED-preview swatches) are
silently skipped since they carry no text.
"""

import _term


def _fg(hexcolor):
    if hexcolor is None:
        return ""
    r = (hexcolor >> 16) & 0xFF
    g = (hexcolor >> 8) & 0xFF
    b = hexcolor & 0xFF
    return "\x1b[38;2;%d;%d;%dm" % (r, g, b)


def _collect_labels(node, out):
    for child in getattr(node, "contents", []):
        if hasattr(child, "text"):
            text = child.text
            if text:
                out.append(_fg(getattr(child, "color", None)) + text + _term.RESET)
        elif hasattr(child, "contents"):
            _collect_labels(child, out)


class ST7735R:
    def __init__(self, display_bus, *, width=128, height=160, rotation=0,
                 bgr=True, auto_refresh=False, **kw):
        self.display_bus = display_bus
        self.width = width
        self.height = height
        self.rotation = rotation
        self.auto_refresh = auto_refresh
        self._root_group = None

    @property
    def root_group(self):
        return self._root_group

    @root_group.setter
    def root_group(self, g):
        self._root_group = g
        self.refresh()

    def refresh(self, *a, **kw):
        labels = []
        if self._root_group is not None:
            _collect_labels(self._root_group, labels)
        _term.set_screen_text("  ".join(labels) if labels else "(blank)")

    def deinit(self):
        pass
