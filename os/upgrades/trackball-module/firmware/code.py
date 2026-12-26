# DFCD trackball module firmware — replaces the Logitech Trackman Marble PCB.
#
# Hardware: Raspberry Pi Pico (RP2040) + PMW3360 sensor breakout + 4 buttons.
# Runs on CircuitPython. The Pico shows up on the deck as a normal USB mouse,
# so no driver or deck software is needed.
#
# Libraries to copy into CIRCUITPY/lib/ (see ../README.md):
#   adafruit_hid/          from the Adafruit CircuitPython library bundle
#   adafruit_bus_device/   from the same bundle
#   pmw3360.py             from github.com/whimsee/CircuitPython_PMW3360 (MIT)
#                          (or: circup install pmw3360 adafruit_hid)
#
# Wiring (Pico GP numbers) — same table as ../README.md:
#   PMW3360  SC (clock) -> GP18   MO (MOSI) -> GP19   MI (MISO) -> GP16
#            SS (CS)    -> GP17   MT (motion, optional) -> GP20
#            VI -> 3V3(OUT) pin 36   GD -> GND
#   Buttons (each from the GP pin to GND, no resistors needed):
#            LEFT -> GP2   RIGHT -> GP3   MIDDLE -> GP4   SCROLL (hold) -> GP5
import time

import board
import digitalio
import usb_hid
from adafruit_hid.mouse import Mouse

try:
    import PMW3360 as pmw          # the library's own examples use this name
except ImportError:
    import pmw3360 as pmw          # file is pmw3360.py in the repo

# ---- settings you may want to change ----
CPI = 800              # sensor resolution: higher = faster cursor (100-12000)
INVERT_X = False       # flip if left/right feels backwards
INVERT_Y = True        # flip if up/down feels backwards
SWAP_XY = False        # set True if the sensor is mounted rotated 90 degrees
SCROLL_DIVIDER = 24    # ball counts per scroll "click" while SCROLL is held
LOOP_DELAY = 0.002     # seconds between reads (~500 Hz)
MAX_LOOPS = None       # tests set a number here; leave None on the Pico

# ---- buttons ----
def make_button(pin):
    b = digitalio.DigitalInOut(pin)
    b.direction = digitalio.Direction.INPUT
    b.pull = digitalio.Pull.UP          # pressed = pin pulled to GND = False
    return b

buttons = {
    Mouse.LEFT_BUTTON: make_button(board.GP2),
    Mouse.RIGHT_BUTTON: make_button(board.GP3),
    Mouse.MIDDLE_BUTTON: make_button(board.GP4),
}
scroll_button = make_button(board.GP5)

# ---- sensor ----
sensor = pmw.PMW3360(board.GP18, board.GP19, board.GP16, board.GP17)
if not sensor.begin():                  # begin() also uploads the sensor's firmware
    print("PMW3360 not found: check the 4 SPI wires and 3V3/GND")
sensor.set_CPI(CPI)

mouse = Mouse(usb_hid.devices)
pressed = set()
scroll_acc = 0


def motion(data):
    """Pull dx/dy out of read_burst(). The library returns a dict; the key
    names follow the Arduino library it was ported from (dx, dy)."""
    dx = data.get("dx", 0)
    dy = data.get("dy", 0)
    if SWAP_XY:
        dx, dy = dy, dx
    if INVERT_X:
        dx = -dx
    if INVERT_Y:
        dy = -dy
    return dx, dy


def clamp(v):
    # USB mouse reports carry -127..127 per report
    return max(-127, min(127, v))


loops = 0
while MAX_LOOPS is None or loops < MAX_LOOPS:
    loops += 1

    # 1) buttons: send a press/release only when something changes
    for code, pin in buttons.items():
        down = not pin.value
        if down and code not in pressed:
            mouse.press(code)
            pressed.add(code)
        elif not down and code in pressed:
            mouse.release(code)
            pressed.discard(code)

    # 2) ball movement
    data = sensor.read_burst()
    if data.get("is_motion", True):
        dx, dy = motion(data)
        if not scroll_button.value:
            # SCROLL held: turn vertical ball movement into wheel clicks
            scroll_acc += dy
            clicks = int(scroll_acc / SCROLL_DIVIDER)
            if clicks:
                scroll_acc -= clicks * SCROLL_DIVIDER
                mouse.move(wheel=clamp(-clicks))
        else:
            scroll_acc = 0
            while dx or dy:             # big moves are split into several reports
                sx, sy = clamp(dx), clamp(dy)
                mouse.move(x=sx, y=sy)
                dx -= sx
                dy -= sy

    time.sleep(LOOP_DELAY)
