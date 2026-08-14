# BadgeHello

BadgeHello turns each badge into a discoverable conference name tag. It
advertises an open Wi-Fi access point named `CCC26|FIRST LAST`; nearby badges
scan for that prefix and display a greeting for the strongest signal.

Edit `FIRST_NAME` and `LAST_NAME` near the top of `code.py` for each attendee.
Names are restricted to printable ASCII and the complete SSID is truncated to
the Wi-Fi limit of 32 bytes.

## Controls

- **SW1:** Scan and greet the strongest nearby BadgeHello badge.
- **SW2:** Cycle through the other badges found in the most recent scan.
- **SW3:** Return to your own nameplate.

No router, password, or `settings.toml` entry is required. Badges do not join
one another; they only advertise and scan. The advertised attendee name is
publicly visible to any nearby device performing a Wi-Fi scan.

The desktop simulator supplies a few fictional nearby attendees. It does not
transmit an actual SSID or scan the computer's Wi-Fi adapter.
