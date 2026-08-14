# Codex Task: GalaxyBadge Sample

Create a new self-contained CircuitPython sample at `samples/GalaxyBadge/` for the Carolina Code Conference 2026 badge.

## Goal

Build a visual/demo badge application based on the existing `samples/Nameplate` sample. Preserve the known-working hardware initialization and pin assignments from Nameplate rather than redesigning the hardware layer.

The application has three modes selected by the badge's three switches:

- **SW1 (IO1): Galaxy mode**
- **SW2 (IO2): ASCII-art mode**
- **SW3 (IO43): Nameplate mode**

The program should boot into Nameplate mode.

## Nameplate mode

Reuse the spirit and behavior of `samples/Nameplate`, including editable `FIRST_NAME` and `LAST_NAME` constants. For the initial sample use `SETH` / `SPEARMAN`.

It does not need all of Nameplate's existing LED pattern/palette controls because the buttons now select application modes. Keep the presentation attractive and readable on the 128x160 display.

## Galaxy mode

Create a lightweight procedural animated starfield/galaxy effect. Do not require GIFs, video, large image assets, or networking.

Prefer direct bitmap/pixel drawing or another memory-efficient technique appropriate for CircuitPython and the 128x160 ST7735R display. A convincing retro starfield is more important than realism. Roughly 40-80 stars is a reasonable starting point, but adjust based on actual memory/performance.

Possible visual behavior:

- dark/black background
- stars with a few brightness levels/colors
- subtle movement or stars moving outward from a center point to suggest traveling through space
- optional simple retro enemy/ship silhouettes for a Galaga/Space-Invaders-era visual feel, but this mode is NOT a game
- NeoPixels may provide a subtle synchronized twinkle if it does not hurt performance

Keep the animation responsive enough that button presses are detected promptly.

## ASCII-art mode

Display small ASCII-art images that fit comfortably on the 128x160 display using `terminalio.FONT` or another library already present in the repository/badge environment.

Include several original/simple pieces such as a rocket, alien, robot, satellite, or similar retro-computing art. Avoid copying copyrighted game sprites/artwork.

Behavior:

- First press of SW2 enters ASCII-art mode.
- Additional SW2 presses while already in ASCII-art mode advance to the next art item.
- Wrap back to the first item after the last.

Target roughly 18-20 characters maximum per line so art fits with margins.

## Input and state

Use a simple application state machine, conceptually:

```python
MODE_NAMEPLATE = 0
MODE_GALAXY = 1
MODE_ASCII = 2
```

Do not use long blocking sleeps for button debounce. Prefer edge detection plus monotonic-time debounce so animations remain smooth.

SW3 should always return immediately to Nameplate mode.

## Hardware constraints

Use the working hardware configuration from `samples/Nameplate/code.py`:

- ST7735R display: 128x160
- NeoPixels: 5 on IO4
- SW1: IO1
- SW2: IO2
- SW3: IO43
- preserve the existing SPI/display/backlight setup unless there is a demonstrated reason to change it

This is a CircuitPython badge with limited RAM/CPU. Favor simple data structures, reuse display objects where practical, and avoid unnecessary allocations in the animation loop.

## Repository deliverables

Create:

- `samples/GalaxyBadge/code.py`
- `samples/GalaxyBadge/README.md`

The README should explain the three controls, what each mode does, customization of the displayed name, and how to copy/deploy the sample using the conventions already documented in this repository.

Do not modify unrelated samples. Keep this as an independent example that can be copied to the badge as `code.py`.