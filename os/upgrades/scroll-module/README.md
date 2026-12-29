# Scroll module: a Pi Pico inside the handle (upstream design)

The left-side scroll module clips onto the deck's rails, and the rail plugs
carry **USB only** (4 wires: power, ground, D+, D−; see the upstream wiki's
chassis guide). So the scroll handle can't be wired straight to the Pi's GPIO
pins once it's a detachable module. The upstream project solved this in
October 2026 with `hardware/scroll.py`: a **Raspberry Pi Pico** inside the
module reads the encoder and buttons and shows up on the deck as a USB mouse.
No driver and no daemon are needed: Linux and FreeCAD see a normal scroll wheel.

Added 2026-12-27 from upstream commit 4967962 (MicroPython, by Martin
Stensgård, merged into ArcticEnrichmentCenter/DFCD-cyberdeck-files).

## Parts

| Part | Qty | Notes |
|---|---|---|
| Raspberry Pi Pico (RP2040) | 1 | ArtronShop ฿164 for a Pico-style board (2026-12-24); check its pin labels match GP0–GP5 |
| EC11 rotary encoder | 1 | Already in `SHOPPING.md` |
| Mode toggle (zoom / scroll) | 1 | The 6 mm ON-ON toggle from the upstream list |
| Scroll / pan toggle | 1 | Second 6 mm toggle |
| 16 mm buttons | 2 | Middle click and right click |
| Short USB cable | 1 | Pico to the module's 4-pin rail plug |

## Wiring (Pico GP numbers, all to GND when pressed or on)

| Pico pin | Connects to | What it does |
|---|---|---|
| GP0 | Encoder A | Each click of the knob |
| GP1 | Encoder B | Tells which way it turned |
| GP2 | Mode toggle | On = **zoom** (sends mouse buttons 4/5); off = scroll/pan. The Pico's LED (GP25) lights in zoom mode |
| GP3 | Button | Middle click |
| GP4 | Button | Right click |
| GP5 | Scroll/pan toggle | On = **scroll** up/down; off = **pan** left/right |
| Encoder C, toggles' and buttons' other legs | GND | Internal pull-ups, so no resistors |

## Flash it

1. Hold BOOTSEL, plug the Pico into your Mac, drop the **MicroPython UF2 for
   the Pico** (version 1.23 or newer, which has USB device support) onto the `RPI-RP2` drive.
2. Install the USB device library: `mpremote mip install usb-device-hid`.
3. Copy the script: `mpremote cp hardware/scroll.py :main.py`, then unplug and
   plug back in.

Turn the knob in a text window on your Mac first. If it scrolls there, it will
scroll on the deck.

## What about `deck-scroll` and the GPIO pins?

`deck-scroll` (in `os/upgrades/`) reads an encoder wired **directly** to GPIO17,
GPIO27 and GPIO22 (`docs/PINOUT.md`). Use that only if you mount an encoder on
the central unit itself. For the detachable scroll module, use the Pico above,
and those three GPIO pins stay free.
