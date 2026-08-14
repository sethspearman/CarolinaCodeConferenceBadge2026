"""The actual pygame window: badge artwork background + a live screen
patch + glowing LED circles + clickable button hotspots.

Layout constants are in the ORIGINAL background-image's pixel coordinate
space (see IMG_PATH); everything is scaled by _scale at draw time, so
resizing the window just means changing WINDOW_W.
"""

import os
import sys

import pygame

import _buttons

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMG_PATH = os.path.join(REPO_ROOT, "img", "Badge Top Down - Green.png")

WINDOW_W = 900

# --- Layout (tune these against a screenshot) --------------------------
LED_POS = [(267, 270), (489, 270), (711, 270), (935, 270), (1164, 270)]
LED_RADIUS = 20

SCREEN_CENTER = (374, 572)
SCREEN_SIZE = (267, 340)
SCREEN_ROTATION = 0

BUTTON_POS = {"IO1": (1219, 407), "IO2": (1219, 545), "IO43": (1219, 683)}
BUTTON_RADIUS = 34

_KEYMAP = None  # filled in lazily once pygame.key constants are available

_win = None
_bg = None
_scale = 1.0
_clock = None
_led_colors = [(0, 0, 0)] * 5
_last_screen = None
_initialized = False


def _s(pt):
    return (pt[0] * _scale, pt[1] * _scale)


def init():
    global _win, _bg, _scale, _clock, _initialized, _KEYMAP
    if _initialized:
        return
    pygame.init()
    raw = pygame.image.load(IMG_PATH)  # can't .convert() before a video mode exists
    w, h = raw.get_size()
    _scale = WINDOW_W / w
    win_h = int(h * _scale)
    _win = pygame.display.set_mode((WINDOW_W, win_h))
    pygame.display.set_caption("CCC 2026 Badge Simulator")
    _bg = pygame.transform.smoothscale(raw.convert(), (WINDOW_W, win_h))
    _clock = pygame.time.Clock()
    _KEYMAP = {
        pygame.K_1: "IO1", pygame.K_2: "IO2",
        pygame.K_3: "IO43", pygame.K_0: "IO0",
    }
    _initialized = True
    _redraw()


def _button_at(pos):
    for name, center in BUTTON_POS.items():
        cx, cy = _s(center)
        r = BUTTON_RADIUS * _scale
        if (pos[0] - cx) ** 2 + (pos[1] - cy) ** 2 <= r * r:
            return name
    return None


def pump_events():
    if not _initialized:
        init()
    dirty = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            os._exit(0)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            name = _button_at(event.pos)
            if name:
                _buttons.pressed[name] = True
                dirty = True
        elif event.type == pygame.MOUSEBUTTONUP:
            for name in _buttons.pressed:
                _buttons.pressed[name] = False
            dirty = True
        elif event.type == pygame.KEYDOWN:
            name = _KEYMAP.get(event.key)
            if name:
                _buttons.pressed[name] = True
                dirty = True
        elif event.type == pygame.KEYUP:
            name = _KEYMAP.get(event.key)
            if name:
                _buttons.pressed[name] = False
                dirty = True
    if dirty:
        _redraw()
    if _clock:
        _clock.tick(60)


def set_leds(colors):
    global _led_colors
    # Several badge samples (notably CCCLogo) animate LEDs forever without
    # ever reading a button.  Button reads also pump pygame events, but those
    # samples would otherwise starve the Windows message queue and appear to
    # hang.  NeoPixel.show() is their natural frame boundary, so service the
    # window and cap the animation rate here.
    pump_events()
    _led_colors = list(colors)
    _redraw()


def set_screen_surface(surface):
    global _last_screen
    _last_screen = surface
    _redraw()


def _redraw():
    if not _initialized:
        return
    _win.blit(_bg, (0, 0))

    if _last_screen is not None:
        sw, sh = SCREEN_SIZE
        scaled = pygame.transform.smoothscale(
            _last_screen, (max(1, int(sw * _scale)), max(1, int(sh * _scale))))
        rotated = pygame.transform.rotate(scaled, SCREEN_ROTATION)
        cx, cy = _s(SCREEN_CENTER)
        rect = rotated.get_rect(center=(cx, cy))
        _win.blit(rotated, rect)

    for (ox, oy), color in zip(LED_POS, _led_colors):
        cx, cy = _s((ox, oy))
        r = LED_RADIUS * _scale
        brightness = max(color) if color else 0
        if brightness > 8:
            glow_r = r * 2.2
            glow = pygame.Surface((int(glow_r * 2), int(glow_r * 2)), pygame.SRCALPHA)
            pygame.draw.circle(glow, (*color, 110), (int(glow_r), int(glow_r)), int(glow_r))
            _win.blit(glow, (cx - glow_r, cy - glow_r))
            pygame.draw.circle(_win, color, (int(cx), int(cy)), int(r))
        else:
            pygame.draw.circle(_win, (35, 35, 35), (int(cx), int(cy)), int(r))
        pygame.draw.circle(_win, (10, 10, 10), (int(cx), int(cy)), int(r), 2)

    for name, center in BUTTON_POS.items():
        cx, cy = _s(center)
        r = BUTTON_RADIUS * _scale
        if _buttons.pressed.get(name):
            pygame.draw.circle(_win, (255, 230, 0), (int(cx), int(cy)), int(r), 5)
        else:
            ring = pygame.Surface((int(r * 2), int(r * 2)), pygame.SRCALPHA)
            pygame.draw.circle(ring, (255, 255, 255, 90), (int(r), int(r)), int(r), 3)
            _win.blit(ring, (cx - r, cy - r))

    pygame.display.flip()
