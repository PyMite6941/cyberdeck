# Screws and hardware

Every screw, pin, rod and connector that the upstream 3D models contain, counted
module by module by `os/image/make_hardware.py`, plus the parts this repo adds.
Each kind has a 3D model (STEP for FreeCAD, STL to look at) in
`hardware-custom/Hardware/`, taken straight from the upstream model so the
size is exactly what the printed parts expect. Counted 2026-12-28.

![Screws and hardware](images/fit-test/5-screws-and-hardware.png)

## From the upstream models

| Part | Central unit | Battery | Trackball | Scroll | External connector | **Total** |
|---|---|---|---|---|---|---|
| M3 × 16 countersunk screw | 6 | 6 | 4 | 4 | 4 | **24** |
| M3 × 6 countersunk screw | 10 | | | | | **10** |
| M6 × 16 button-head screw (side rails) | 6 | | | | | **6** |
| M2 × 6 button-head screw | 2 | | | | | **2** |
| 10.7 × 4 mm countersunk ring for M3 (under the bottom rails) | 6 | | | | | **6** |
| 0B self-locking connector, panel socket (+ its plug) | 6 | | | | | **6 pairs** |
| 8 mm steel rod, 189 mm (screen slide) | 2 | | | | | **2** |
| Screen release pin, 4 × 20 mm (cut from an M4 screw or rod) | 1 | | | | | **1** |

The sizes to buy are the nearest standard lengths: the model's overall length
for a countersunk screw is its standard length; for a button-head screw the
head is added on top.

## Not in the models, from the upstream build guide

| Part | Qty | Where |
|---|---|---|
| M3 × 35 screw | 4 | One per picatinny clamp (one clamp per module) |
| Linear bearings for the 8 mm rods (LM8UU type) | 2 or more | Bearing housings in the upper chassis; check how many your housings take before ordering |
| Springs from ballpoint pens | 2 | Screen release, antenna latch |
| ~~The keyboard's own screws~~ | — | Not needed here: the keyboard sits on the printed tray (below) |

## Printed instead of bought

`os/image/make_printed_hardware.py` makes these in
`hardware-custom/Printed hardware/` (STEP, STL and 3MF; print them in PETG):

| Part | Print | Replaces / does |
|---|---|---|
| Keyboard tray, left + right half | 1 each | Holds a 60% board out of its case. It drops over the six keyboard posts (no screws); the board sits on its 4 mm rim with thin double-sided tape. Two halves because 284 mm is longer than the A1 bed |
| Pi spacer, 8 mm | 4 | M2.5 × 8 brass standoffs under the Pi 5 |
| Rail ring, 10.7 × 4 mm | 6 | The countersunk metal rings under the bottom rails (metal ones are stronger if you find them) |
| Lower chassis left + right with short keyboard pegs | 1 each | The upstream lower chassis halves: pegs cut from 5 mm to 2 mm so the tray fits, and a pocket in the left half's back wall for the keyboard's USB plug |
| Regulator mount plate | 1 | Holds the Pololu 5 V regulator (in `hardware-custom/Hardware/`) |

![Printed hardware](images/fit-test/8-printed-hardware.png)

## Bought, added by this repo

| Part | Qty | Where |
|---|---|---|
| M3 × 14 countersunk screw | 4 | **Instead of 4 of the M3 × 16** rail screws: the four under the keyboard. A 16 mm one pokes 1 mm above the keyboard posts; a 14 mm one stops 1 mm below and still bites the boss |
| M2.5 × 16 screw + M2.5 nut | 4 each | Up through the floor, a printed Pi spacer and the Pi; nut on top |
| M3 × 8 screw + M3 nut | 4 | Regulator plate to the floor |
| Small zip ties | 2 | Hold the regulator in its pocket on the plate |
| USB-C 90° down-angle adapter, short | 1 | On the keyboard's USB port, so the cable drops into the pocket and runs under the tray |
| Thin double-sided tape | a strip | Keyboard to the tray rim (foam tape is too thick) |

## Shopping summary

Buy a **countersunk M3 assortment that includes 6, 14, 16 and 35 mm** (20 × 16,
4 × 14, 10 × 6, 4 × 35), **6 × M6 × 16 button-head**, **2 × M2 × 6**,
**4 × M2.5 × 16 + 4 nuts**, a short USB-C down-angle adapter, and
**2 × 8 mm rods** cut to 189 mm (or 200 mm rods cut down). The heat-set insert assortment in `docs/FIRST-ORDER.md` covers the
printed parts' threaded holes.

To count again, or remake the printed hardware, after the upstream files change:

```
python3 os/image/make_hardware.py
python3 os/image/make_printed_hardware.py
```
