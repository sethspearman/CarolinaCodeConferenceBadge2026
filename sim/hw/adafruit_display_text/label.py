"""Fake `adafruit_display_text.label` module -- just holds the fields the
terminal renderer reads (.text, .color); layout fields are stored but
unused since there's no real pixel canvas.
"""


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
        # Approximates terminalio.FONT's 6x14 glyph cell -- real badge
        # code only uses this for coarse layout/bounce math, not exact
        # pixel measurement, so an approximation is fine here.
        width = len(self.text) * 6 * self.scale
        height = 14 * self.scale
        return (0, 0, width, height)
