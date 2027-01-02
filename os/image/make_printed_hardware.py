# Printable versions of the small hardware, plus the keyboard tray, so most of
# it comes off the A1 instead of from a shop. Real screws, rods, bearings and
# the 0B connectors still have to be bought (docs/HARDWARE.md).
#
#     pip install build123d
#     python3 os/image/make_printed_hardware.py            # all parts
#     python3 os/image/make_printed_hardware.py --no-chassis   # skip the chassis edit
#
# Writes hardware-custom/Printed hardware/ (STEP + STL + 3MF for each):
#   Keyboard tray left/right half
#                            a frame on the six keyboard bosses that holds a 60%
#                            board out of its case; two halves because it is
#                            longer than the A1 bed
#   Pi spacer x4             8 mm spacers under the Pi 5 (M2.5 screw through)
#   Rail ring x6             the 10.7 x 4 mm countersunk rings under the rails
#   Lower chassis left/right with short keyboard pegs
#                            the upstream lower chassis halves with the six
#                            keyboard pegs cut from 5 mm to 2 mm (they locate
#                            the tray) and, on the left, a pocket in the back
#                            wall for the keyboard's down-angle USB plug
# Coordinates for the tray and chassis are the upstream STEP's (see fit_test.py).
import os
import sys

from build123d import (Align, Box, Circle, Cone, Cylinder, Mesher, Pos, Rectangle, Rot,
                       export_step, extrude,
                       export_stl, import_step)

MIN = (Align.CENTER, Align.CENTER, Align.MIN)

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEPS = os.environ.get("DFCD_STEPS", os.path.join(ROOT, "hardware", "DFCD STEP files"))
OUT = os.path.join(ROOT, "hardware-custom", "Printed hardware")
os.makedirs(OUT, exist_ok=True)

# keyboard bay, measured from the upstream central unit (fit_test.py, FIT-TEST.md)
BOSS_TOP = -24.0                     # shoulders of the six keyboard bosses
KB_HOLES = [(18.7, 17.9), (24.2, 86.9), (134.1, 17.9), (143.4, 91.7),
            (248.5, 17.9), (262.2, 86.9)]
INSERT_BOSSES = [(68.2, 71.3), (218.2, 71.3), (68.2, 1.3), (218.2, 1.3)]  # tops at y=-23
TRAY_T = 2.0                         # tray thickness -> keyboard PCB sits at y=-22
TRAY_X0, TRAY_X1 = 1.2, 285.2        # inside the 286.4 mm narrowest part of the bay
TRAY_Z0, TRAY_Z1 = 0.4, 96.0         # ribs at the back wall start at z=96.4
BORDER = 4.0                         # the board rests on a 4 mm rim, pads and arms;
                                     # hot-swap sockets hang into the windows
KB_DEPTH = 94.6                      # standard (GH60) 60% board
KB_CZ = 47.65                        # bay is z 0..95.3 above y=-15, so centre the board
PEG_TOP = BOSS_TOP + 2.0             # pegs cut down to the tray's top face
PEG_HOLE_R = 2.45                    # pegs are about 4.2 mm across
TRAY_SPLIT = 144.2                   # middle of the centre rib; each half < 256 mm
BACK_STOP = (50.0, 280.0)            # x range of the low back stop (clear of the USB port)
# USB: a GH60-style board has its port at the back edge near x=18. The back
# wall is only ~0.4 mm behind the board, so the lower chassis gets a pocket
# there for a down-angle USB plug, and the cable runs forward under the tray.
USB_POCKET = (4.0, 40.0, -28.5, -15.0, 95.0, 103.5)   # x0,x1,y0,y1,z0,z1

def save(part, name, deck=False):
    """STEP keeps deck coordinates (drops into the upstream assembly); for
    deck parts the STL/3MF are turned Y-up -> Z-up, floor side on the bed."""
    export_step(part, os.path.join(OUT, name + ".step"))
    if deck:
        part = Rot(90, 0, 0) * part
        pb = part.bounding_box()
        part = Pos(-pb.center().X, -pb.center().Y, -pb.min.Z) * part
    export_stl(part, os.path.join(OUT, name + ".stl"))
    try:
        m = Mesher()
        m.add_shape(part)
        m.write(os.path.join(OUT, name + ".3mf"))
    except RuntimeError:
        # the upstream chassis solids aren't watertight enough for 3MF; the
        # STL slices fine (Bambu Studio repairs it on import)
        print("  (no 3MF for %s; use the STL)" % name)
    bb = part.bounding_box()
    print("%-44s %.1f x %.1f x %.1f mm  valid=%s  %.1f cm3" % (
        name, bb.size.X, bb.size.Y, bb.size.Z, part.is_valid, part.volume / 1000))


def _box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def keyboard_tray():
    """A frame in deck coordinates (X across, Y up, Z depth) that sits on the
    six keyboard boss shoulders, dropped over the shortened pegs (no screws).
    The chassis walls locate the board left, right and front; a low stop at
    the back keeps it from sliding, and thin double-sided tape on the rim
    stops rattles.
    Drawn flat in a sketch (sketch x = deck X, sketch y = -deck Z), then
    extruded and turned so the extrusion points up (+Y)."""
    def rect(x0, x1, z0, z1):
        return Pos((x0 + x1) / 2, -(z0 + z1) / 2) * Rectangle(x1 - x0, z1 - z0)

    sk = rect(TRAY_X0, TRAY_X1, TRAY_Z0, TRAY_Z1)
    sk -= rect(TRAY_X0 + BORDER, TRAY_X1 - BORDER, TRAY_Z0 + BORDER, TRAY_Z1 - BORDER)
    for hx, hz in KB_HOLES:
        # a round pad on each boss, joined to the nearest rim by an arm
        sk += Pos(hx, -hz) * Circle(5.0)
        sk += rect(hx - 3, hx + 3, TRAY_Z0, hz) if hz < 48 else rect(hx - 3, hx + 3, hz, TRAY_Z1)
    sk += rect(141.2, 147.2, TRAY_Z0, TRAY_Z1)          # middle rib over the chassis seam
    sk &= rect(TRAY_X0, TRAY_X1, TRAY_Z0, TRAY_Z1)      # keep the pads inside the outline
    for hx, hz in KB_HOLES:
        sk -= Pos(hx, -hz) * Circle(PEG_HOLE_R)         # drops over the shortened pegs
    sk -= rect(USB_POCKET[0], USB_POCKET[1], 94.5, TRAY_Z1 + 1)   # down-angle USB plug
    flat = extrude(sk, TRAY_T)
    for bx, bz in INSERT_BOSSES:
        # the rail-screw bosses stand 1 mm above the shoulders: a 1.2 mm deep
        # recess underneath clears them and keeps the rim in one piece
        flat -= Pos(bx, -bz, 0) * Cylinder(4.4, 1.2, align=MIN)
    # back stop, 3 mm tall, behind the board
    zb0 = KB_CZ + KB_DEPTH / 2 + 0.1
    flat += Pos((BACK_STOP[0] + BACK_STOP[1]) / 2, -(zb0 + TRAY_Z1) / 2, TRAY_T + 1.5) * Box(
        BACK_STOP[1] - BACK_STOP[0], TRAY_Z1 - zb0, 3.0)
    return Pos(0, BOSS_TOP, 0) * Rot(-90, 0, 0) * flat


def pi_spacer():
    # 6 mm OD, M2.5 clearance, 8 mm tall
    return Cylinder(3.0, 8.0, align=MIN) - Cylinder(1.45, 8.0, align=MIN)


def rail_ring():
    # 10.7 x 4 mm ring with a countersink for an M3 flat-head screw (as modelled upstream)
    r = Cylinder(5.35, 4.0, align=MIN) - Cylinder(1.65, 4.0, align=MIN)
    r -= Pos(0, 0, 4.0 - 1.7) * Cone(1.65, 3.2, 1.7, align=MIN)
    return r


def chassis_without_pegs():
    solids = import_step(os.path.join(STEPS, "Central unit.step")).solids()
    lower = {"Lower chassis left with short keyboard pegs": solids[11],
             "Lower chassis right with short keyboard pegs": solids[10]}
    for name, s in lower.items():
        before = s.volume
        cut = s
        for hx, hz in KB_HOLES:
            # shorten each peg from 5 mm to 2 mm: it still locates the tray
            # but no longer reaches the keyboard
            cut = cut - Pos(hx, PEG_TOP + 5.0, hz) * Rot(90, 0, 0) * Cylinder(3.0, 10.0)
        if "left" in name:
            cut = cut - _box(*USB_POCKET)
        print("%s: removed %.0f mm3" % (name, before - cut.volume))
        save(cut, name, deck=True)


if __name__ == "__main__":
    if "--chassis-only" in sys.argv:
        chassis_without_pegs()
        sys.exit()
    # 284 mm is longer than the A1's 256 mm bed, so the tray prints as two
    # halves split down the middle rib. Each half is a closed frame held by
    # its own screws; the board sitting across both keeps them in line.
    tray = keyboard_tray()
    export_step(tray, os.path.join(OUT, "Keyboard tray - assembled reference.step"))
    left = tray & _box(-10, TRAY_SPLIT, -40, 0, -10, 110)
    right = tray & _box(TRAY_SPLIT, 300, -40, 0, -10, 110)
    save(left, "Keyboard tray left half", deck=True)
    save(right, "Keyboard tray right half", deck=True)
    save(pi_spacer(), "Pi spacer (print 4)")
    save(rail_ring(), "Rail ring (print 6)")
    if "--no-chassis" not in sys.argv:
        chassis_without_pegs()
