# Fit test: the bought parts inside the printed case

Before buying, every part on the first order was modelled at its real size
and placed inside the upstream DFCD central unit (the STEP file in
`hardware/DFCD STEP files/`), then checked for collisions and gaps. Done
2026-12-28 with `os/image/fit_test.py`; the numbers below are its output
(`hardware-custom/Fit test/fit-report.txt`).

This is a virtual test against the 3D model. Print one picatinny clamp and
the lower chassis first to check your printer's tolerances on the real thing.

![Inside the case with the screen lifted off](images/fit-test/1-inside-screen-removed.png)

![Whole central unit](images/fit-test/2-whole-central-unit.png)

## Results

| Part (size used) | Result | Closest gap |
|---|---|---|
| **Raspberry Pi 5** on **M2.5 × 8 standoffs** | Fits | 2.0 mm |
| Pi 5 USB / Ethernet block (16 mm tall) | Fits | 4.0 mm |
| Pi 5 Active Cooler (63.5 × 42.5, 13.7 mm tall) | Fits | 3.6 mm |
| Pololu 5 V regulator on its printed plate | Fits | sits on the plate |
| **10.1" panel, 235 × 143 × 5.5 mm** | Fits | about 1 mm each side |
| 10.1" panel, 229 × 149 mm | **Doesn't fit** (3 mm too tall for the pocket) | — |
| Screen driver board (~100 × 60 × 12) | Fits | 2.4 mm |
| **Keyboard in its own case** (NOS C-450 290 × 99.5 × 37, or a 60% case 293 × 102 × 38) | **Doesn't fit** | — |
| 60% keyboard **out of its case**, normal switches (~26 mm) | **Doesn't fit** (about 1.5 mm too tall) | — |
| 60% keyboard **out of its case**, normal switches + low DSA keycaps (~23 mm) | Fits | 1.6 mm above it |
| 60% keyboard **out of its case**, low-profile switches (~18 mm) | Fits | 6.6 mm above it |
| Keychron K9 Pro **in its own case** (287 × 97.5 × 23.5, Keychron spec) | **Only with trimming**: 1 mm under the screen base, but it touches the walls and ribs in a few places (about 1.2 cm³ in all) and needs the six pegs cut off | — |

## What each result means for buying

### Raspberry Pi 5: fits, with longer standoffs

The Pi sits on the floor of the bay with no printed posts under it, so it
needs standoffs. A rail screw comes up through the floor under the middle of the
board and stands 6 mm proud, so short
5 mm standoffs would press the board onto it. **Use M2.5 × 8 standoffs.**
With those, the cooler and the USB ports still clear the sliding screen base
by 4 mm.

![Cut through the Pi bay](images/fit-test/3-cut-pi-bay.png)

### Screen: buy a 235 × 143 mm panel

The pocket in the screen frame is 237 × 146 mm, and the bezel lip sits about
6 mm above the pocket floor. The common **235 × 143 mm** 10.1" 1280 × 800
module fits with about 1 mm to spare on each side. A panel listed as
229 × 149 mm is 3 mm too tall in one direction and won't go in. Check the
listing's outline drawing for these two numbers before you buy.

### Keyboard: the tight one

The keyboard lives under the sliding screen. That space is **286 × 95 mm**
and only **24.6 mm tall** above the six posts the keyboard screws to. So:

- **No keyboard fits inside its own case.** Cases are 35–40 mm tall. The
  upstream builder screwed the keyboard's inner part to those six posts with
  the keyboard's own screws, without the bottom of its case.
- A **60% keyboard taken out of its case** (the plate and circuit board
  inside are 285 × 94.6 mm on most 60% boards) fits the width and depth.
  With normal-height switches and keycaps it comes out about 26 mm tall,
  about 1.5 mm too much. Low "DSA"-style keycaps can save that, but it's
  close: measure from the bottom of the circuit board to the top of the
  tallest key before you commit.
- A **low-profile 60%** (short, flat switches) fits with room to spare.
- The one ready-made keyboard that comes close in its own case is the
  **Keychron K9 Pro** (low-profile, 23.5 mm tall with keycaps). It clears the
  screen base by 1 mm but rubs the walls and ribs in a few places, and the
  six pegs would have to be cut off. It wasn't found in Thai shops on
  2026-12-29 and was out of stock on Keychron's own site. The K9 Max is
  25 mm tall, so it doesn't fit.
- The six posts are placed for the upstream author's NOS C-450 keyboard. Any
  other keyboard's screw holes will be somewhere else, so it needs a printed
  adapter plate (easy to make once you've picked the keyboard and measured its
  holes) or double-sided mounting tape.
- Two rail screws poke 1 mm above the posts under the keyboard. They only
  matter if your keyboard's underside is flat right above them.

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

The parts it placed are saved as `hardware-custom/Fit test/Fit test parts.step`,
so you can open them in FreeCAD next to the upstream STEP to look around.
