# Codex Task: MiniShooter Sample

Create a new self-contained CircuitPython sample at `samples/MiniShooter/` for the Carolina Code Conference 2026 badge.

## Goal

Build a tiny playable retro fixed-screen space shooter inspired by the general feel of early arcade shooters such as Space Invaders, Galaxian, and Galaga, but use entirely simple/original graphics and behavior. Do not reproduce copyrighted sprites, names, sounds, layouts, or artwork.

The game should be intentionally small, readable, responsive, and appropriate for the badge's 128x160 display and CircuitPython hardware.

## Controls

- **SW1 (IO1): move left**
- **SW2 (IO2): move right**
- **SW3 (IO43): fire**

Holding left/right should allow useful continuous movement if practical. Fire should have a modest cooldown so the player cannot create an unlimited number of bullets.

After game over, define an intuitive restart action such as pressing SW3.

## Gameplay

Keep gameplay simple:

- player ship stays near the bottom of the screen
- enemies begin near the top and move/dive/fall toward the player
- player fires upward
- bullets disappear when they leave the screen
- enemies disappear when hit
- increase score for hits
- if an enemy reaches/collides with the player or bottom danger area, remove a life or end the game
- show score at the top
- optionally show 3 lives if memory/complexity remains reasonable
- difficulty may gradually increase by enemy speed/spawn rate

Prioritize a stable playable loop over feature count.

## Art direction

Keep all graphics deliberately primitive and original. The charm should come from motion and gameplay, not detailed artwork.

Examples:

- player: tiny triangle/chevron or 5-10 pixel ship
- enemies: tiny V/W/box/bug-like pixel shapes
- bullets: 1-2 pixel vertical lines
- stars: single pixels
- explosions: very brief 3-5 pixel bursts

Do not depend on external image assets unless there is a strong technical reason. Prefer `displayio.Bitmap`, `bitmaptools`, TileGrid, or other lightweight facilities already available on the badge.

A sparse animated starfield behind the game is desirable if it does not compromise frame rate or memory.

## Hardware

Start from the known-working initialization in `samples/Nameplate/code.py`; do not invent new pin assignments or unnecessarily rewrite the hardware setup.

Known configuration:

- ST7735R display: 128x160
- NeoPixels: 5 on IO4
- SW1: IO1
- SW2: IO2
- SW3: IO43
- preserve existing SPI/display/backlight initialization from Nameplate

NeoPixels are optional for gameplay. If used, keep them subtle: perhaps flash briefly for firing, hits, lives, or game over. Do not let LED effects complicate the game loop.

## Performance and implementation

This is CircuitPython on constrained hardware.

- avoid per-frame creation/destruction of many display objects
- prefer preallocated/reused game objects or simple fixed-size collections
- keep active bullet/enemy counts bounded
- use `time.monotonic()` for frame timing, input timing, firing cooldowns, and debounce
- avoid blocking sleeps in the active game loop
- target a smooth retro-game feel rather than a specific FPS
- use simple collision rectangles/pixel bounds rather than expensive collision algorithms
- call `display.refresh()` at a controlled rate

Structure the code clearly enough to be educational as a repository sample. Small helper classes/functions are fine, but avoid unnecessary architecture for such a small game.

## Suggested states

A minimal state machine is useful:

```python
STATE_PLAYING = 0
STATE_GAME_OVER = 1
```

An optional short title screen is fine, but not required.

## Repository deliverables

Create:

- `samples/MiniShooter/code.py`
- `samples/MiniShooter/README.md`

The README should describe controls, gameplay, implementation approach, hardware assumptions, and deployment using the repository's existing conventions.

Do not modify unrelated samples. Keep MiniShooter independently deployable by copying its `code.py` to the badge as `code.py`.

## Success criteria

The first version is successful if it is fun enough to demonstrate for a minute or two at the conference, controls respond reliably, the display remains stable, and the code is simple enough for another attendee to understand and modify.