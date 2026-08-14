"""Shared font cache for the GUI renderer -- approximates terminalio.FONT
(a small bitmap font, ~6px wide per glyph at scale=1) using a real
monospace system font so label.bounding_box and the actual on-screen
rendering agree with each other.
"""

import pygame

pygame.font.init()

_POINT_SIZE_AT_SCALE_1 = 13  # tuned so glyph width lands close to 6px
_CACHE = {}


def get_font(scale):
    scale = max(1, int(scale))
    if scale not in _CACHE:
        size = _POINT_SIZE_AT_SCALE_1 * scale
        # pygame.font.Font(None, ...) uses pygame's bundled default font --
        # avoids pygame.font.SysFont()'s slow first-call Windows font-list
        # scan (can take 20+ seconds on some machines).
        f = pygame.font.Font(None, size)
        _CACHE[scale] = f
    return _CACHE[scale]
