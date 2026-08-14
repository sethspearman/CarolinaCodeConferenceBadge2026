"""Shared terminal renderer -- draws two live, in-place-updated lines:
one for the 5-pixel NeoPixel strip, one for the LCD's text content.

Both neopixel.py (.show()) and adafruit_st7735r.py (.refresh()) write
into this shared surface so the two lines never fight each other.
"""

import sys

RESET = "\x1b[0m"

_led_colors = [(0, 0, 0)] * 5
_screen_text = ""
_initialized = False


def _fg(rgb):
    r, g, b = rgb
    return "\x1b[38;2;%d;%d;%dm" % (r, g, b)


def _bg(rgb):
    r, g, b = rgb
    return "\x1b[48;2;%d;%d;%dm" % (r, g, b)


def _ensure_init():
    global _initialized
    if not _initialized:
        sys.stdout.write("\n\n")
        _initialized = True


def _redraw():
    _ensure_init()
    led_row = "  LEDS   " + "".join(_bg(c) + "    " + RESET for c in _led_colors)
    screen_row = "  SCREEN " + (_screen_text if _screen_text else "(blank)")
    sys.stdout.write(
        "\x1b[2A\r\x1b[K" + led_row + "\n\x1b[K" + screen_row + "\n"
    )
    sys.stdout.flush()


def set_leds(colors):
    global _led_colors
    _led_colors = list(colors)
    _redraw()


def set_screen_text(text):
    global _screen_text
    _screen_text = text
    _redraw()
