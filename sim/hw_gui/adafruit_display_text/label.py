"""GUI `adafruit_display_text.label` -- real font metrics via pygame so
bounding_box (used by DVDBounce's bounce math) matches what's actually
drawn on screen.
"""

import _fonts


class Label:
    def __init__(self, font, *, text="", color=0xFFFFFF, scale=1,
                 x=0, y=0, background_color=None, **kw):
        self.font = font
        self.text = text
        self.color = color
        self.scale = scale
        self.x = x
        self.y = y
        self.background_color = background_color
        self.anchor_point = (0.0, 0.0)
        self.anchored_position = (0, 0)

    @property
    def bounding_box(self):
        w, h = _fonts.get_font(self.scale).size(self.text or " ")
        return (0, 0, w, h)
