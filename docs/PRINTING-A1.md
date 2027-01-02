# Printing the deck on a Bambu Lab A1

Checked 2026-12-24 by measuring every `.3mf` in `hardware/DFCD mesh files/`
and `hardware-custom/` (86 files) with a small script that reads the mesh
vertices.

## Does it fit?

**Yes, every part fits the A1's 256 × 256 × 256 mm bed.** The biggest pieces
(lower chassis halves, screen bases, screen frames, picatinny rail) are
**214.7 mm** on their longest side, which leaves ~20 mm of margin on each side.
Only the keyboard tray (284 mm) is split, into two halves.

| Group | Files | Longest part (mm) | Solid volume (cm³) |
|---|---|---|---|
| Central unit / Chassis | 17 | 215 | 543 |
| Central unit / Screen | 19 | 215 | 372 |
| Central unit / Dragchain | 3 (print 10–14 segments + 2 ends) | 27 | 3 each set |
| Right side / Battery module | 9 | 97 | 180 |
| Right side / Trackball module | 4 | 117 | 76 |
| Right side / Picatinny clamps | 8 | 47 | 27 |
| Left side / Scroll module | 11 | 157 | 100 |
| Left side / External connector module | 3 | 77 | 76 |
| Left side / Picatinny clamps | 8 | 47 | 27 |
| hardware-custom / Screen frame (LED frame + raised GPIO lid) | 2 | 215 | 95 |
| hardware-custom / Comms module | 2 | 82 | 50 |
| hardware-custom / Switch module (privacy switches) | 2 | 74 | 38 |
| hardware-custom / Net module (v0 — measure your adapters first) | 2 | 104 | 59 |
| hardware-custom / Hardware / Regulator mount plate | 1 | 80 | 17 |
| hardware-custom / Printed hardware / Keyboard tray (left + right half) | 2 | 143 | 8 |
| hardware-custom / Printed hardware / Pi spacers (print 4) + rail rings (print 6) | 2 | 11 | 3 |
| hardware-custom / Printed hardware / Lower chassis left + right with short keyboard pegs | 2 (instead of the upstream lower chassis halves) | 215 | 213 |
| hardware-custom / Trackball module (sensor cradle, replaces the Marble cup) | 1 | 52 | 18 |
| hardware-custom / Camera module (body, lid, shutter) | 3 | 48 | 29 |

"Solid volume" is the part as if printed 100% solid: **~1,600 cm³ total**. With
3 walls and 20% infill a part uses roughly half of that, so the whole deck is
about **0.9 kg of filament**. Buy **1.5 kg** to cover supports, the dragchain,
reprints and test pieces.

Print the two `Lower chassis ... with short keyboard pegs` files from
`hardware-custom/Printed hardware/` **instead of** the upstream lower chassis
halves: the keyboard pegs are cut down so the keyboard tray fits, and the left
half has a pocket for the keyboard's USB plug. They come as STL only (the
upstream solids won't convert to 3MF cleanly); Bambu Studio opens them fine.
The keyboard tray is 284 mm long, more than the bed, so it comes as two halves.
Print the tray, spacers and rings in PETG, flat side down, 100% infill for the
spacers and rings.

Use `Right screen frame with LED` from `hardware-custom/` **instead of** the
upstream `Rigth screen frame`, and the `GFPIO lid raised 12mm` instead of
`GFPIO lid` if you fit the RTC or a tall header. (Upstream spells "right" as
"rigth" in many file names; that's expected.)

## Which plastic

Heat is the deciding factor. PLA starts to soften around 55–60 °C,
which a deck left in a car or in direct sun can reach.

| Parts | Plastic | Why |
|---|---|---|
| Chassis, screen bases, screen frames, rails, clamps, levers, strap/sling mounts, battery module | **PETG** | Heat and load; the clamps and strap mounts carry the deck's weight |
| Buttons, vents, lids, dragchain, comms module | PLA is fine | Small, no load (PETG also fine) |

If you print the whole thing in PLA for a first test fit, that's a good idea;
reprint the load-bearing parts in PETG afterwards.

## A1 settings that work

| Setting | PLA (your usual) | PETG |
|---|---|---|
| Nozzle | 200–210 °C | 235–245 °C |
| Bed | 55–65 °C | 70–80 °C |
| Plate | Textured PEI | Textured PEI (or smooth PEI + glue stick so it doesn't fuse to the plate) |
| Cooling fan | 100% | 30–50% (stronger layers) |
| Speed | Bambu "Standard" | Bambu "Standard" or slower for big flat parts |
| Walls / infill — structural parts | 3 walls, 20% gyroid | 3–4 walls, 25% gyroid |
| Walls / infill — clamps, levers, strap mounts | — | **4 walls, 100% infill** (they hold the deck at shoulder height) |
| Walls / infill — cosmetic parts | 2 walls, 15% | 2 walls, 15% |
| Supports | Tree, only where Bambu Studio's overhang check asks for it | same |

Tips for the 215 mm flat parts (lower chassis, screen bases):

- Lay them flat as exported. Add a 5 mm brim on the corners if the corners lift.
- The A1 is an open bed-slinger; keep it out of a fan's or air-con's draught
  when printing PETG, or the long edges can warp.
- Bambu Studio flags ~15 upstream meshes as non-manifold; click **Repair** when
  asked. These are export artefacts, not design faults (see `SIZING.md`).

## Fasteners

- **Heat-set inserts:** M3 (most panels and clamps) and M2.5 (Pi and power board
  mounts). Press them in with a soldering iron at ~220 °C for PLA or ~245 °C for
  PETG, straight down, then let them cool before screwing.
- **Screws:** an M2.5 + M3 socket-head assortment (6–20 mm) covers the build;
  the comms module needs 4× M3 for the lid and 2× M3 for the rail clamp.
- **Screen slide:** 2 × 8 mm steel rods + LM8UU-type linear bearings.

## Print order

Print in the order you'll assemble, so you can test-fit as you go:

1. **Test pieces:** one picatinny clamp set + a short rail — checks that your
   tolerances let the lever snap closed.
2. **Central unit chassis** (lower halves, upper C 1–4, bearing housings).
3. **Screen** (bases, frames, buttons, vents, antenna release).
4. **Battery module** — fit an NP-F pack before printing the rest.
5. **Trackball, scroll, external-connector modules.**
6. **Dragchain** (10–14 segments + 2 ends), the **comms module** and the
   **switch module** (print the lid labels-up; fill the engraving with paint).

At typical A1 speeds the full set is roughly 50–70 hours of printing.
