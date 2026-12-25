# Generate the DFCD privacy switch module (v1, parametric).
#
# A clamp-on pod with three 6 mm-bushing mini toggle switches — WIFI, BT, USB —
# wired back to the Pi's header through a 4-pin 0B self-locking connector
# (GND + GPIO6 + GPIO12 + GPIO13). Software side: os/upgrades/bin/deck-killswitch.
# Docs: docs/KILL-SWITCHES.md.
#
# Mounts with the same picatinny rail clamp and 30 mm bolt pattern as the
# comms module. Guard ribs between the levers stop a bag strap flipping them.
#
# This script uses build123d (pure Python, no FreeCAD needed):
#     pip install build123d
#     python3 os/image/make_switch_module.py
# The .step it writes opens in FreeCAD for further edits.
#
# All dimensions mm.
import os

from build123d import (Align, Box, BuildPart, BuildSketch, Cylinder, Locations, Mesher,
                       Mode, Plane, Pos, Text, export_step, export_stl, extrude)

# ---- parameters ----
EXT_X, EXT_Y, EXT_Z = 74.0, 44.0, 30.0   # body outside (W x D x H)
WALL = 2.5
FLOOR = 2.5
LID_T = 3.0                # MTS-102 style toggles clamp panels up to ~4 mm
TOGGLE_D = 6.4             # 6 mm (M6x0.75) bushing clearance
TOGGLE_PITCH = 20.0        # centre-to-centre between the three toggles
TOGGLE_Y = 2.0             # toggles sit a little behind centre, labels in front
RIB_T, RIB_H, RIB_L = 2.0, 9.0, 22.0     # lever guard ribs on the lid
CONN_D = 9.2               # 0B panel socket (M9x0.6 thread) on the -X end
BOLT_SPACING = 30.0        # base bolts to the rail clamp (match your clamp)
BOLT_D = 3.4               # M3 clearance
INSET = 5.0                # lid-screw boss inset from the corners
BOSS_D, PILOT_D = 8.0, 2.7 # M3 self-tap into the boss
ENGRAVE = 0.6              # label depth on the lid
LABELS = ("WIFI", "BT", "USB")

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTDIR = os.path.join(BASE, "hardware-custom", "Switch module")
os.makedirs(OUTDIR, exist_ok=True)

corners = [(sx * (EXT_X / 2 - INSET), sy * (EXT_Y / 2 - INSET))
           for sx in (-1, 1) for sy in (-1, 1)]
toggle_x = [-TOGGLE_PITCH, 0.0, TOGGLE_PITCH]

# ---- body: open-top shell, origin at the centre of the floor's underside ----
with BuildPart() as body:
    Box(EXT_X, EXT_Y, EXT_Z, align=(Align.CENTER, Align.CENTER, Align.MIN))
    with Locations((0, 0, FLOOR)):
        Box(EXT_X - 2 * WALL, EXT_Y - 2 * WALL, EXT_Z,
            align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
    # corner bosses for the lid screws
    for (bx, by) in corners:
        with Locations((bx, by, FLOOR)):
            Cylinder(BOSS_D / 2, EXT_Z - FLOOR, align=(Align.CENTER, Align.CENTER, Align.MIN))
            Cylinder(PILOT_D / 2, EXT_Z - FLOOR, align=(Align.CENTER, Align.CENTER, Align.MIN),
                     mode=Mode.SUBTRACT)
    # 0B connector hole through the -X end wall, centred on the wall
    with Locations(Pos(-EXT_X / 2, 0, EXT_Z / 2)):
        Cylinder(CONN_D / 2, WALL * 3, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    # rail-clamp bolt holes through the floor
    for dx in (-BOLT_SPACING / 2, BOLT_SPACING / 2):
        with Locations((dx, 0, 0)):
            Cylinder(BOLT_D / 2, FLOOR * 3, mode=Mode.SUBTRACT)

# ---- lid: plate + guard ribs + toggle holes + engraved labels ----
with BuildPart() as lid:
    Box(EXT_X, EXT_Y, LID_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    # guard ribs: one each side of every toggle (4 ribs), standing on the lid
    for rx in (-1.5 * TOGGLE_PITCH, -0.5 * TOGGLE_PITCH, 0.5 * TOGGLE_PITCH, 1.5 * TOGGLE_PITCH):
        with Locations((rx, TOGGLE_Y, LID_T)):
            Box(RIB_T, RIB_L, RIB_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    for tx in toggle_x:
        with Locations((tx, TOGGLE_Y, 0)):
            Cylinder(TOGGLE_D / 2, LID_T * 3, mode=Mode.SUBTRACT)
    for (bx, by) in corners:
        with Locations((bx, by, 0)):
            Cylinder(BOLT_D / 2, LID_T * 3, mode=Mode.SUBTRACT)
    # labels: switch name in front of each toggle, "ON" behind it (lever toward ON = on)
    top = Plane.XY.offset(LID_T)
    with BuildSketch(top) as names:
        for tx, word in zip(toggle_x, LABELS):
            with Locations((tx, TOGGLE_Y - 12.5)):
                Text(word, font_size=5.0)
    extrude(names.sketch, amount=-ENGRAVE, mode=Mode.SUBTRACT)
    with BuildSketch(top) as ons:
        for tx in toggle_x:
            with Locations((tx, TOGGLE_Y + 9.5)):
                Text("ON", font_size=3.5)
    extrude(ons.sketch, amount=-ENGRAVE, mode=Mode.SUBTRACT)

for part, name in ((body.part, "Switch module body"), (lid.part, "Switch module lid")):
    export_step(part, os.path.join(OUTDIR, name + ".step"))
    export_stl(part, os.path.join(OUTDIR, name + ".stl"))
    mesher = Mesher()
    mesher.add_shape(part)
    mesher.write(os.path.join(OUTDIR, name + ".3mf"))
    bb = part.bounding_box()
    print("%-20s %.1f x %.1f x %.1f  solids=%d valid=%s  volume=%.1f cm3"
          % (name, bb.size.X, bb.size.Y, bb.size.Z, len(part.solids()),
             part.is_valid, part.volume / 1000.0))
print("SWITCH_DONE %s" % OUTDIR)
