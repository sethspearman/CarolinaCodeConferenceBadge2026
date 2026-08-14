"""GUI `adafruit_st7735r` -- composites the sample's real displayio scene
tree (Bitmaps/Palettes/TileGrids/Labels) into an actual 128x160 pygame
Surface, which _gui.py then scales/rotates onto the badge artwork.
"""

import pygame

import _fonts
import _gui


def _to_rgb(color):
    return ((color >> 16) & 0xFF, (color >> 8) & 0xFF, color & 0xFF)


def _resolve_position(child, size):
    anchor_point = getattr(child, "anchor_point", (0.0, 0.0))
    anchored_position = getattr(child, "anchored_position", (0, 0))
    if anchor_point != (0.0, 0.0) or anchored_position != (0, 0):
        w, h = size
        ax, ay = anchored_position
        fx, fy = anchor_point
        return (ax - w * fx, ay - h * fy)
    return (getattr(child, "x", 0), getattr(child, "y", 0))


def _render_label(lbl, surface):
    if not lbl.text:
        return
    font = _fonts.get_font(lbl.scale)
    text_surf = font.render(lbl.text, True, _to_rgb(lbl.color))
    pos = _resolve_position(lbl, text_surf.get_size())
    surface.blit(text_surf, pos)


def _render_tilegrid(tg, surface):
    bitmap = getattr(tg, "bitmap", None)
    palette = getattr(tg, "pixel_shader", None)
    if bitmap is None or palette is None:
        return
    w, h = bitmap.width, bitmap.height
    ox, oy = tg.x, tg.y
    transparent = getattr(palette, "is_transparent", lambda i: False)
    for yy in range(h):
        run_start = 0
        run_val = bitmap[0, yy] if w > 0 else None
        for xx in range(1, w + 1):
            v = bitmap[xx, yy] if xx < w else None
            if v != run_val:
                if run_val is not None and not transparent(run_val) and run_val < len(palette):
                    color = _to_rgb(palette[run_val])
                    pygame.draw.rect(surface, color,
                                      (ox + run_start, oy + yy, xx - run_start, 1))
                run_start = xx
                run_val = v


def _render_node(node, surface):
    for child in getattr(node, "contents", []):
        if hasattr(child, "text"):
            _render_label(child, surface)
        elif hasattr(child, "bitmap"):
            _render_tilegrid(child, surface)
        elif hasattr(child, "contents"):
            _render_node(child, surface)


class ST7735R:
    def __init__(self, display_bus, *, width=128, height=160, rotation=0,
                 bgr=True, auto_refresh=False, **kw):
        self.display_bus = display_bus
        self.width = width
        self.height = height
        self._root_group = None
        self._surface = pygame.Surface((width, height))

    @property
    def root_group(self):
        return self._root_group

    @root_group.setter
    def root_group(self, g):
        self._root_group = g
        self.refresh()

    def refresh(self, *a, **kw):
        self._surface.fill((0, 0, 0))
        if self._root_group is not None:
            _render_node(self._root_group, self._surface)
        _gui.set_screen_surface(self._surface)

    def deinit(self):
        pass
