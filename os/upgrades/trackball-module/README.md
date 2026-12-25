# DIY trackball electronics (replaces the Logitech Trackman Marble)

The upstream trackball module was drawn around the PCB and 40 mm ball of a
**Logitech Trackman Marble**, which Logitech no longer makes. This swaps the
Marble's electronics for parts you can buy new: a **Raspberry Pi Pico** and a
**PMW3360** optical sensor — the same pairing open-source trackballs like
Ploopy's and jfedor2's use. The Pico appears on the deck as an ordinary USB
mouse, so the deck needs no driver.

Status (2026-12-25): **firmware written and tested against fake hardware**;
the printed sensor carrier that holds the PMW3360 under the ball inside the
upstream module is the next step (it needs the module's internal mounting
measured).

## Parts

| Part | Qty | Notes |
|---|---|---|
| Raspberry Pi Pico (RP2040) | 1 | Official, or a Pico-pinout RP2040 board (ArtronShop ฿164, 2026-12-24) |
| **PMW3360 (or PMW3389) breakout with lens** | 1 | Must include the LM19-LSI lens. Search "PMW3360 module"; ~US$10–30 (unchecked). Board ~28 × 21 mm |
| 40 mm ball | 1 | The Marble's ball if you find a used one; a 40 mm table-tennis ball works for testing |
| Ball supports | 3 | 2.5–3 mm steel or ceramic balls pressed into the cup (if the module's cup expects the Marble's own supports) |
| Buttons | 4 | The 12 × 12 tactile buttons already in `SHOPPING.md`, or Omron D2F micro switches for a nicer click |
| Hook-up wire, short micro-USB cable | — | USB goes to a rail USB port like the other modules |

## Wiring (Pico GP numbers)

| From | Pico pin | Notes |
|---|---|---|
| PMW3360 SC (clock) | GP18 | SPI0 |
| PMW3360 MO (MOSI) | GP19 | SPI0 |
| PMW3360 MI (MISO) | GP16 | SPI0 |
| PMW3360 SS (chip select) | GP17 | |
| PMW3360 MT (motion) | GP20 | optional, not used by the firmware yet |
| PMW3360 VI / GD | 3V3(OUT) pin 36 / GND | the breakout runs on 3.3 V or 5 V |
| LEFT button | GP2 → GND | no resistors: internal pull-ups |
| RIGHT button | GP3 → GND | |
| MIDDLE button | GP4 → GND | |
| SCROLL button (hold) | GP5 → GND | hold it and roll the ball up/down to scroll |

This matches the comms module's SPI pins, so if you've built that you already
know the wiring.

## Flash it

1. Hold BOOTSEL on the Pico, plug it into your Mac, drop the **CircuitPython
   UF2 for the Pico** onto the `RPI-RP2` drive.
2. Copy into `CIRCUITPY/lib/`: `adafruit_hid/` and `adafruit_bus_device/` (from
   the Adafruit CircuitPython bundle) and `pmw3360.py` from
   `whimsee/CircuitPython_PMW3360` (MIT). Or: `circup install adafruit_hid pmw3360`.
3. Copy `firmware/code.py` to `CIRCUITPY/`. It restarts and the ball moves the
   cursor.

Test it on your Mac first: it's a plain USB mouse, so if it works there it will
work on the deck.

## Tuning (top of `code.py`)

- `CPI` — cursor speed (800 is a good start; the sensor goes to 12,000).
- `INVERT_X`, `INVERT_Y`, `SWAP_XY` — fix directions depending on how the sensor
  sits under the ball.
- `SCROLL_DIVIDER` — how much ball movement makes one scroll click.

If the cursor doesn't move, open the serial console (`screen
/dev/tty.usbmodem*` on the Mac) and look for *PMW3360 not found*. If the sensor
is found but `read_burst()` returns different key names than `dx`/`dy`, print
one result and change `motion()` to match.

## Mounting notes for the carrier (next step)

- The PMW3360 needs the ball surface about **2.4 mm** below its lens's
  reference plane (PixArt datasheet). Too far and it loses tracking; that's
  what the sensor's lift setting is for.
- The lens must look straight up at the ball's centre line.
- The carrier will be a printed bracket that screws into the trackball
  module where the Marble PCB used to sit, with the breakout's two holes
  (24 mm apart) as its mounting points.
