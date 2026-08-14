"""
BadgeHello -- advertise your name and greet a nearby conference badge.

Each badge creates an open Wi-Fi access point named CCC26|<name>. Press
SW1 to scan for other BadgeHello access points and greet the strongest
one. SW2 cycles through the discovered people. SW3 returns to your own
nameplate.
"""

FIRST_NAME = "SETH"
LAST_NAME = "SPEARMAN"

import time
import board
import busio
import digitalio
import displayio
import fourwire
import neopixel
import terminalio
import wifi
import adafruit_st7735r
from adafruit_display_text import label


SSID_PREFIX = "CCC26|"
MY_NAME = (FIRST_NAME + " " + LAST_NAME).strip()


def make_ssid(name):
    # A Wi-Fi SSID may contain at most 32 bytes. Names are kept ASCII here
    # so slicing by character also enforces the byte limit.
    safe = "".join(c if 32 <= ord(c) <= 126 else "?" for c in name)
    return (SSID_PREFIX + safe)[:32]


MY_SSID = make_ssid(MY_NAME)

pixels = neopixel.NeoPixel(board.IO4, 5, brightness=0.25, auto_write=False)
pixels.fill((0, 0, 0))
pixels.show()


def button(pin):
    result = digitalio.DigitalInOut(pin)
    result.switch_to_input(pull=digitalio.Pull.UP)
    return result


sw1 = button(board.IO1)
sw2 = button(board.IO2)
sw3 = button(board.IO43)

font_cs = digitalio.DigitalInOut(board.IO9)
font_cs.direction = digitalio.Direction.OUTPUT
font_cs.value = True

backlight = digitalio.DigitalInOut(board.IO5)
backlight.direction = digitalio.Direction.OUTPUT
backlight.value = False

displayio.release_displays()
spi = busio.SPI(clock=board.IO12, MOSI=board.IO11)
display_bus = fourwire.FourWire(
    spi,
    command=board.IO6,
    chip_select=board.IO10,
    reset=board.IO7,
    baudrate=8_000_000,
)
display = adafruit_st7735r.ST7735R(
    display_bus,
    width=128,
    height=160,
    rotation=0,
    bgr=True,
    auto_refresh=False,
)

scene = displayio.Group()
background = displayio.Bitmap(128, 160, 1)
background_palette = displayio.Palette(1)
background_palette[0] = 0x00182A
scene.append(displayio.TileGrid(background, pixel_shader=background_palette))

heading = label.Label(terminalio.FONT, text="MY BADGE", color=0x40FFFF)
heading.anchor_point = (0.5, 0.5)
heading.anchored_position = (64, 16)
scene.append(heading)

line1 = label.Label(terminalio.FONT, text="", scale=2, color=0xFFFFFF)
line1.anchor_point = (0.5, 0.5)
line1.anchored_position = (64, 60)
scene.append(line1)

line2 = label.Label(terminalio.FONT, text="", scale=2, color=0xFFFF00)
line2.anchor_point = (0.5, 0.5)
line2.anchored_position = (64, 86)
scene.append(line2)

status = label.Label(terminalio.FONT, text="", color=0x80A0A0)
status.anchor_point = (0.5, 0.5)
status.anchored_position = (64, 120)
scene.append(status)

footer = label.Label(
    terminalio.FONT,
    text="1:scan  2:next  3:me",
    color=0x608080,
)
footer.anchor_point = (0.5, 0.5)
footer.anchored_position = (64, 150)
scene.append(footer)

display.root_group = scene


def split_name(name):
    words = name.split(" ", 1)
    first = words[0][:10]
    last = words[1][:10] if len(words) > 1 else ""
    return first, last


def show_me(message="advertising"):
    first, last = split_name(MY_NAME)
    heading.text = "MY BADGE"
    line1.text = first
    line2.text = last
    status.text = message
    pixels.fill((0, 20, 45))
    pixels.show()
    display.refresh()


def show_greeting(person, index, count):
    first, last = split_name(person["name"])
    heading.text = "HELLO"
    line1.text = first
    line2.text = last + "!" if last else "!"
    status.text = "%d/%d  signal %d dBm" % (index + 1, count, person["rssi"])
    for i in range(5):
        pixels[i] = (0, 90, 25) if i <= index % 5 else (0, 5, 2)
    pixels.show()
    display.refresh()


def scan_people():
    status.text = "looking nearby..."
    display.refresh()
    found = {}
    try:
        for network in wifi.radio.start_scanning_networks():
            ssid = network.ssid
            if not ssid.startswith(SSID_PREFIX) or ssid == MY_SSID:
                continue
            name = ssid[len(SSID_PREFIX):].strip()
            if not name:
                continue
            previous = found.get(ssid)
            if previous is None or network.rssi > previous["rssi"]:
                found[ssid] = {"name": name, "rssi": network.rssi}
    finally:
        wifi.radio.stop_scanning_networks()
    people = list(found.values())
    people.sort(key=lambda person: -person["rssi"])
    return people


try:
    wifi.radio.start_ap(ssid=MY_SSID, channel=6, max_connections=1)
    ap_message = "visible as " + MY_SSID
    print("BadgeHello: advertising", MY_SSID)
except Exception as error:
    ap_message = "Wi-Fi AP failed"
    print("BadgeHello: AP failed:", error)

show_me(ap_message)
backlight.value = True

people = []
selected = 0
prev1 = prev2 = prev3 = True

while True:
    value1, value2, value3 = sw1.value, sw2.value, sw3.value
    pressed1 = (not value1) and prev1
    pressed2 = (not value2) and prev2
    pressed3 = (not value3) and prev3
    prev1, prev2, prev3 = value1, value2, value3

    if pressed1:
        people = scan_people()
        selected = 0
        if people:
            show_greeting(people[selected], selected, len(people))
        else:
            show_me("no BadgeHello people found")
        time.sleep(0.15)
    elif pressed2 and people:
        selected = (selected + 1) % len(people)
        show_greeting(people[selected], selected, len(people))
        time.sleep(0.15)
    elif pressed3:
        show_me(ap_message)
        time.sleep(0.15)

    time.sleep(0.02)
