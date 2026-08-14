# Badge simulator (desktop, no hardware required)

Runs the **real, unmodified** `code.py` files from the CCC 2026 badge repo
on your laptop, by shimming the CircuitPython-only modules they import
(`board`, `digitalio`, `neopixel`, `displayio`, `adafruit_st7735r`,
`adafruit_display_text`, ...). Nothing in `hw/` or `hw_gui/` is a copy of
the real badge code -- they're fake hardware layers that the real sample
scripts run on top of, unchanged.

Two front ends share the same idea, different renderers:

- **`run_gui.py`** -- a real window styled to look like the badge
  (`img/Badge Concept - Green.png`), with a live LCD patch, glowing
  NeoPixels, and clickable buttons. Start here.
- **`run_sample.py`** -- a plain-terminal fallback (2 lines of colored
  ANSI text: LEDs + screen). Useful if pygame isn't installed, or your
  terminal doesn't like the GUI.

Verified working (actually run through both entry points, not just
written) against every sample in the repo as of 2026-08-13:

| Sample       | Status                                                             |
|--------------|---------------------------------------------------------------------|
| Launcher     | Full menu, countdown, dynamic discovery, NVM persistence, exec handoff |
| LEDLab       | Full -- all 16 patterns / 10 palettes / 4 speeds                   |
| Nameplate    | Full -- edit FIRST_NAME/LAST_NAME and it Just Works                |
| MorseCode    | Full                                                                 |
| DVDBounce    | Full                                                                 |
| WiFiScanner  | Runs; no real networks found (simulator has no radio) -- shows the sample's own "no networks found" state |
| Weather      | Runs; no real WiFi -- shows the sample's own real "WIFI ERROR / press BOOT to retry" screen |
| CCCLogo      | Runs; the logo bitmap itself doesn't render but nothing crashes    |

## GUI mode (recommended)

```
pip install pygame

python run_gui.py                              # boots the Launcher menu
python run_gui.py path\to\samples\LEDLab\code.py   # run one sample directly
```

**Controls:** click SW1/SW2/SW3 directly on the badge artwork, or use the
keyboard (`1`/`2`/`3`, `0`=BOOT). Close the window or Ctrl+C in the
terminal to quit.

The LCD content is real pixel graphics (not text-only) -- actual
`displayio` Bitmaps/Palettes/TileGrids and `adafruit_display_text` Labels
are rasterized into a real 128x160 surface and blitted onto the badge
artwork, rotated/scaled to roughly match the screen's position. The 5
NeoPixels render as glowing circles positioned over the real LED pads.

Layout constants (LED positions, screen position/size/rotation, button
hotspots) live at the top of `hw_gui/_gui.py` as plain tuples if you want
to nudge the alignment further.

## Terminal mode (fallback)

```
python run_sample.py
```

**Controls** (must be a real interactive terminal, not piped/redirected):
`1`/`2`/`3`/`0` for SW1/SW2/SW3/BOOT, Ctrl+C to quit. Shows two
live-updating lines: LED colors as colored blocks, and the LCD's text
content -- text only, no real pixel layout. Needs a terminal that
honors ANSI cursor-positioning escapes (Windows Terminal or a modern
PowerShell/Git Bash); some hosts print the raw escape codes instead of
interpreting them.

## What's NOT simulated (either mode)

- **Real WiFi.** `wifi`/`socketpool`/`ssl`/`adafruit_requests` are stubs
  that always fail to connect, so Weather and WiFiScanner show their own
  built-in "no connection" states rather than real data.
- **The badge artwork itself isn't pixel-perfect.** The background is a
  3D concept render (`img/Badge Concept - Green.png`), not a flat/top-down
  photo, so the screen overlay's position/rotation is a hand-tuned
  approximation, not a true perspective match.
- **Precise text metrics (terminal mode only).** `run_sample.py`'s
  `Label.bounding_box` is a fixed 6x14px/glyph approximation; GUI mode
  uses real font metrics instead, so it's more accurate.

## Files

- `run_gui.py` / `run_sample.py` -- entry points. Both shim the module
  path, patch `open`/`os.listdir`/`os.stat` so the Launcher's
  `/samples/...` drive-root-style paths resolve into your real repo
  checkout, then `exec()` the real sample file.
- `hw/` -- terminal-mode fake hardware modules.
- `hw_gui/` -- GUI-mode overrides (real pixel `displayio`, pygame-backed
  `neopixel`/`adafruit_st7735r`, click/keyboard `digitalio`) plus `_gui.py`
  (the actual window) and `_buttons.py` (shared button state). Anything
  it doesn't override (`board`, `busio`, `wifi`, ...) falls through to
  the plain `hw/` versions -- both entry points share those.
- Delete `sim/` entirely any time; it's fully self-contained and separate
  from the actual badge firmware code.
