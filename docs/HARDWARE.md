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
| The keyboard's own screws | 6 | Keyboard to its posts (or an adapter plate) |

## Added by this repo

| Part | Qty | Where |
|---|---|---|
| M2.5 × 8 hex standoff (female–female) | 4 | Under the Pi 5 (see `docs/FIT-TEST.md` for why 8 mm) |
| M2.5 × 5 screw | 8 | Pi to standoffs, standoffs to floor |
| Regulator mount plate (print it) | 1 | Right-hand bay, holds the Pololu 5 V regulator |
| M3 × 8 screw + M3 nut | 4 | Regulator plate to the floor |
| Small zip ties | 2 | Hold the regulator in its pocket on the plate |

## Shopping summary

Buy a **countersunk M3 assortment that includes 6, 16 and 35 mm** (about 40
screws in all), **6 × M6 × 16 button-head**, **2 × M2 × 6**, the M2.5
standoff kit above, and **2 × 8 mm rods** cut to 189 mm (or 200 mm rods cut
down). The heat-set insert assortment in `docs/FIRST-ORDER.md` covers the
printed parts' threaded holes.

To count again after the upstream files change:

```
python3 os/image/make_hardware.py
```
