# Fit test: the bought parts inside the printed case

Before buying, every part on the first order was modelled at its real size
and placed inside the upstream DFCD central unit (the STEP file in
`hardware/DFCD STEP files/`), then checked for collisions and gaps. Done
2026-12-28 (keyboard tray added 2026-12-29) with `os/image/fit_test.py`; the numbers below are its output
(`hardware-custom/Fit test/fit-report.txt`).

This is a virtual test against the 3D model. Print one picatinny clamp and
the lower chassis first to check your printer's tolerances on the real thing.

![Inside the case with the screen lifted off](images/fit-test/1-inside-screen-removed.png)

![Whole central unit](images/fit-test/2-whole-central-unit.png)

## Results

| Part (size used) | Result | Closest gap |
|---|---|---|
| **Raspberry Pi 5** on **8 mm spacers** (printed, or M2.5 × 8 standoffs) | Fits | 2.0 mm |
| Pi 5 USB / Ethernet block (16 mm tall) | Fits | 4.0 mm |
| Pi 5 Active Cooler (63.5 × 42.5, 13.7 mm tall) | Fits | 3.6 mm |
| Pololu 5 V regulator on its printed plate | Fits | sits on the plate |
| **10.1" panel, 235 × 143 × 5.5 mm** | Fits | about 1 mm each side |
| 10.1" panel, 229 × 149 mm | **Doesn't fit** (3 mm too tall for the pocket) | — |
| Screen driver board (~100 × 60 × 12) | Fits | 2.4 mm |
| **Keyboard in its own case** (NOS C-450 290 × 99.5 × 37, or a 60% case 293 × 102 × 38) | **Doesn't fit** | — |
| **Printed keyboard tray** (two halves) on the six posts | Fits | sits on the posts |
| 60% board (285 × 94.6) **on the tray**, MX switches + **DSA** keycaps (21.6 mm above the board's underside) | **Fits** | 1.0 mm under the screen; 0.35 mm front and back |
| 60% board on the tray, low-profile switches and keycaps (~16 mm) | **Fits** | 6.6 mm under the screen |
| 60% board on the tray, MX switches + the usual Cherry-height keycaps (~24 mm) | **Doesn't fit** (2.5 mm too tall) | — |
| Hot-swap switch sockets (1.8 mm under the board), anywhere under it | Fits, **with M3 × 14 screws** in the four rail spots under the keyboard | 0.3 mm |
| Keychron K9 Pro **in its own case** (287 × 97.5 × 23.5, Keychron spec) | **Only with trimming**: 1 mm under the screen base, but it touches the walls and ribs in a few places (about 1.2 cm³ in all) and needs the six pegs cut off | — |

## What each result means for buying

### Raspberry Pi 5: fits, on 8 mm spacers

The Pi sits on the floor of the bay with no printed posts under it, so it
needs spacers. A rail screw comes up through the floor under the middle of the
board and stands 6 mm proud, so short 5 mm spacers would press the board onto
it. **Use 8 mm:** the printed Pi spacers with M2.5 × 16 screws up through the
floor holes and nuts on top, or M2.5 × 8 brass standoffs. Either way the
cooler and the USB ports still clear the sliding screen base by 4 mm.

![Cut through the Pi bay](images/fit-test/3-cut-pi-bay.png)

### Screen: buy a 235 × 143 mm panel

The pocket in the screen frame is 237 × 146 mm, and the bezel lip sits about
6 mm above the pocket floor. The common **235 × 143 mm** 10.1" 1280 × 800
module fits with about 1 mm to spare on each side. A panel listed as
229 × 149 mm is 3 mm too tall in one direction and won't go in. Check the
listing's outline drawing for these two numbers before you buy.

### Keyboard: a 60% board on the printed tray

The keyboard lives under the sliding screen. That space is **286 × 95.3 mm**
at the top (the back wall comes forward a little above the floor) and only
**24.6 mm tall** above the six posts. No keyboard fits inside its own case
(cases are 35–40 mm tall), so the plan is a **60% board taken out of its
case**, or bought without one, sitting on a printed tray.

How it goes together:

1. Print the two `Lower chassis ... with short keyboard pegs` halves instead
   of the upstream ones. Their six keyboard pegs are 2 mm tall instead of
   5 mm, and the left half has a pocket in the back wall for the USB plug.
2. Use **M3 × 14** screws (not 16) for the four bottom-rail screws under the
   keyboard. A 16 mm one pokes 1 mm above the posts and would hit a switch
   socket.
3. Drop the two tray halves over the pegs. No screws: the pegs locate it.
4. Put thin double-sided tape on the rim and set the board on it. The chassis
   walls hold it left, right and front (0.35 mm spare front and back, so it
   only goes in one way), a low stop holds the back, and the screen base
   above stops it lifting.
5. Plug a short **down-angle** USB adapter into the board. The plug drops into
   the pocket, and the cable runs under the tray (there's 5 mm there) to the
   front-left corner, where the floor opens into the Pi bay.

What fits:

- **MX switches with DSA keycaps** (flat keycaps, all one height): 21.6 mm,
  **1.0 mm** under the screen base. Most boards ship with Cherry- or
  OSA-height keycaps, which are about 2.5 mm too tall, so swap them for a
  DSA set.
- **Low-profile switches and keycaps**: about 16 mm, lots of room.
- **Hot-swap boards** have small sockets 1.8 mm under the board. They hang
  into the tray's open windows and clear everything once the four 14 mm
  screws are in. Before you tape the board down, hold the tray against its
  underside: if a socket lands on the rim, a pad or the middle rib, trim
  that spot off the tray with flush cutters (it's 2 mm plastic).
- The **front two corners** of the board's metal plate meet the case's
  rounded corners. If the board won't drop in, take about 1 mm off those two
  corners with a file.
- The **USB port** has to be on the back edge within 40 mm of the left end
  (GH60-style boards have it about 18 mm in). For a board with the port
  elsewhere, change `USB_POCKET` in `os/image/make_printed_hardware.py` and
  run it again.
- The **Keychron K9 Pro** in its own case still only fits with trimming (rubs
  the walls and ribs), so the tray route is the one to use.

![Side cut through the keyboard bay with the tray](images/fit-test/6-keyboard-tray-side-cut.png)

![Looking down at the tray in the bay](images/fit-test/7-keyboard-tray-top.png)

![Cut through the keyboard bay](images/fit-test/4-cut-keyboard-bay.png)

### Battery and trackball

- The NP-F970 (70.7 × 39.3 × 59.7 mm) clips onto the outside of the battery
  module, like on a camera, so there's nothing inside for it to hit.
- The trackball sensor cradle was checked against the trackball module when
  it was designed (zero overlap, `os/upgrades/trackball-module/`).

## How the test works (for changing it)

1. The mounting holes were found by slicing the central unit's 3D model:
   the Pi's 58 × 49 mm hole pattern is in one half of the floor, six
   counterbored keyboard holes in the other half, and four M3 holes on a
   64 × 67.5 mm pattern in the right-hand bay (used for the regulator plate).
2. Each bought part is a box (or a few boxes) of its real size, placed from
   those holes.
3. The script intersects every box with every printed part and measures the
   closest gap. A part "fits" when nothing overlaps.

Sizes marked "est." in `fit_test.py` are typical sizes, not measured from the
exact listing. When you have a part in hand or a listing with a drawing,
change its numbers at the top of the script and run it again:

```
python3 os/image/fit_test.py
```

It uses the printed tray and the short-peg chassis halves from
`hardware-custom/Printed hardware/` when they're there, so run
`python3 os/image/make_printed_hardware.py` first after changing the tray.

The parts it placed are saved as `hardware-custom/Fit test/Fit test parts.step`,
so you can open them in FreeCAD next to the upstream STEP to look around.
