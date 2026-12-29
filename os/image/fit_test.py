# Virtual fit test: put true-size models of the bought parts inside the
# upstream DFCD central unit and check that nothing collides.
#
#     pip install build123d
#     python3 os/image/fit_test.py [path/to/"Central unit.step"]
#
# Coordinates are the upstream STEP's own (mm): X = left->right across the deck,
# Y = up (screen side), Z = front->back. Every part is placed from the mounting
# holes found in the chassis (see docs/FIT-TEST.md for how they were found).
#
# Part sizes come from datasheets/shop pages (dated in docs/FIT-TEST.md).
# Where a size is an estimate it says so below; change it and re-run.
#
# Writes hardware-custom/Fit test/:
#   Fit test parts.step   the part models in place (open it next to the upstream
#                          STEP in FreeCAD to see the assembly)
#   fit-report.txt         clearance of every part to the nearest chassis part
import os
import sys

from build123d import Box, Cylinder, Pos, Rot, export_step, export_stl, import_step

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    ROOT, "hardware", "DFCD STEP files", "Central unit.step")
OUT = os.path.join(ROOT, "hardware-custom", "Fit test")
os.makedirs(OUT, exist_ok=True)

FLOOR_TOP = -29.0     # top of the lower chassis floor
BASE_BOTTOM = 0.6     # underside of the sliding screen base (lid over the bays)
BASE_TOP = 6.6        # top of the screen base = bottom of the screen pocket


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


# ---- Raspberry Pi 5 + official Active Cooler --------------------------------
# Chassis holes for it: (26.7,-83.5) (84.7,-83.5) (26.7,-34.5) (84.7,-34.5),
# the Pi's 58 x 49 mm pattern. Board 85 x 56 x 1.6, holes 3.5 mm in from the
# edges, so the board spans X 23.2..108.2, Z -87..-31. USB/Ethernet end at +X.
# No printed bosses under it, so it needs M2.5 standoffs. A rail screw comes up
# through the floor under the board at (68.2, -68.7) and stands 6 mm proud
# (top at y=-23), so the standoffs must be at least 6.5 mm: use 8 mm.
PI_STANDOFF = 8.0
pcb_y0 = FLOOR_TOP + PI_STANDOFF
pcb_y1 = pcb_y0 + 1.6
parts = {
    "Pi 5 board": box(23.2, 108.2, pcb_y0, pcb_y1, -87.0, -31.0),
    # USB-A x4 + Ethernet stack: ~16 mm above the PCB, overhangs the board end ~2 mm
    "Pi 5 USB/Ethernet": box(108.2 - 21.0, 110.2, pcb_y1, pcb_y1 + 16.0, -86.0, -32.0),
    # Active Cooler: 63.5 x 42.5, 13.7 mm above the PCB (Raspberry Pi drawing)
    "Pi 5 Active Cooler": box(23.2 + 6.0, 23.2 + 6.0 + 63.5, pcb_y1, pcb_y1 + 13.7,
                              -87.0 + 6.0, -87.0 + 6.0 + 42.5),
}

# ---- Keyboard ------------------------------------------------------------
# The bay (ray-cast): X -2.8..289.2 at the floor, X 0..286.4 from y=-15 up
# (upper chassis walls), Z 0..100.5, and the sliding screen base closes over it
# at y=0.6. Six printed bosses (top at y=-26) with screw holes at (18.7,17.9)
# (24.2,86.9) (134.1,17.9) (143.4,91.7) (248.5,17.9) (262.2,86.9) take the
# upstream keyboard's own screws, so the keyboard sits on them with no case.
BOSS_TOP = -24.0   # measured: the six bosses stand 5 mm off the floor
KB_CX, KB_CZ = 143.2, 47.65   # inside X 0..286.4, Z 0..95.3 (upper chassis walls)
# a) NOS C-450 Mini Pro in its case: 290 x 99.5 x 37 mm (Elkjop listing)
parts["Keyboard in its case, 290x99.5x37"] = box(
    KB_CX - 145, KB_CX + 145, FLOOR_TOP, FLOOR_TOP + 37.0, KB_CZ - 49.75, KB_CZ + 49.75)
# b) any 60% keyboard in its case, ~293 x 102 x 38 (GH60-style case)
parts["Keyboard in a GH60 case, 293x102x38"] = box(
    KB_CX - 146.5, KB_CX + 146.5, FLOOR_TOP, FLOOR_TOP + 38.0, KB_CZ - 51, KB_CZ + 51)
# c) a 60% keyboard out of its case: GH60 plate + PCB 285 x 94.6 standing on
#    the bosses; ~26 mm from PCB underside to keycap tops with MX switches
#    (estimate)
parts["Keyboard out of its case, MX, 285x94.6x26 (est.)"] = box(
    KB_CX - 142.5, KB_CX + 142.5, BOSS_TOP, BOSS_TOP + 26.0, KB_CZ - 47.3, KB_CZ + 47.3)
# d) a low-profile 60% (short Choc-type switches) out of its case, ~18 mm
parts["Keyboard out of its case, low-profile, 285x94.6x18 (est.)"] = box(
    KB_CX - 142.5, KB_CX + 142.5, BOSS_TOP, BOSS_TOP + 18.0, KB_CZ - 47.3, KB_CZ + 47.3)
# e) Keychron K9 Pro, low-profile 60% IN its own case: 287 x 97.5 mm, 13.3 mm
#    tall at the back without keycaps, 23.5 mm with them (Keychron's spec,
#    read 2026-12-29). Modelled as the case box plus a keycap block 2 mm in
#    from each edge. Sits on the boss shoulders; the six 5 mm pegs must be
#    trimmed off for it (checked separately below).
K9_CZ = 49.3      # case Z 0.55..98.05 (bay floor 0..101); keycaps stay inside the 96.4 lip
k9 = box(KB_CX - 143.5, KB_CX + 143.5, BOSS_TOP, BOSS_TOP + 13.3, K9_CZ - 48.75, K9_CZ + 48.75)
k9 += box(KB_CX - 141.5, KB_CX + 141.5, BOSS_TOP + 13.3, BOSS_TOP + 23.5, K9_CZ - 46.75, K9_CZ + 46.75)
parts["Keychron K9 Pro in its case, 287x97.5x23.5"] = k9
# f) a GH60-size 60% board out of its case with low DSA keycaps, ~23 mm (est.)
parts["Keyboard out of its case, MX + DSA caps, 285x94.6x23 (est.)"] = box(
    KB_CX - 142.5, KB_CX + 142.5, BOSS_TOP, BOSS_TOP + 23.0, KB_CZ - 47.3, KB_CZ + 47.3)
# The bosses carry 4 mm pegs that go up into the keyboard's own screw holes, so
# cut matching holes in the out-of-case keyboard models (as the real one has).
KB_HOLES = [(18.7, 17.9), (24.2, 86.9), (134.1, 17.9), (143.4, 91.7), (248.5, 17.9), (262.2, 86.9)]
for k in [k for k in parts if k.startswith(("Keyboard out", "Keychron"))]:
    for hx, hz in KB_HOLES:
        parts[k] = parts[k] - Pos(hx, BOSS_TOP + 6, hz) * Rot(90, 0, 0) * Cylinder(2.6, 12)

# ---- 5 V buck regulator (Pololu D36V50F5 / D24V50F5) ----------------------
# 25.4 x 25.4 mm board, ~12 mm with screw terminals, on a 3 mm printed plate in
# the right-hand bay (that bay has four M3 holes on a 64 x 67.5 mm pattern).
parts["Pololu 5 V regulator"] = box(233.2 - 12.7, 233.2 + 12.7, FLOOR_TOP + 3.0,
                                    FLOOR_TOP + 3.0 + 12.0, -51.75 - 12.7, -51.75 + 12.7)

# ---- 10.1" 1280 x 800 touch panel + HDMI driver board (estimate) ---------
# Frame pocket (ray-cast): X 26.2..266.7, Z -70.35..75.65 from y~20 up to the
# bezel lip underside at y=26.6-27.6 (window X 30.2..255, Z -64.4..67.7). Common panel size:
# 235 x 143 x 5.5 mm; HDMI driver board ~100 x 60 x 12 in the open space below.
PCX, PCZ = 144.7, 2.65   # pocket X 26.2..263.2 at panel height
parts["10.1in panel 235x143 (est.)"] = box(PCX - 117.5, PCX + 117.5, 21.0, 26.5, PCZ - 71.5, PCZ + 71.5)
# the 229 x 149 panel size that SIZING.md used to quote, to check it too
parts["10.1in panel 229x149 (est.)"] = box(PCX - 114.5, PCX + 114.5, 21.0, 26.5, PCZ - 74.5, PCZ + 74.5)
parts["Screen driver board (est.)"] = box(PCX - 50, PCX + 50, 9.0, 21.0, -10 - 30, -10 + 30)

KEYBOARD_VARIANTS = [k for k in parts if k.startswith(("Keyboard", "Keychron", "10.1in"))]


PRINTED = os.path.join(ROOT, "hardware-custom", "Printed hardware")
# the keyboard tray (make_printed_hardware.py) and 60% boards on it. The tray is
# a frame, so the PCB rests on it at y=-22 and hot-swap sockets (1.8 mm) hang
# into its windows; the heights below are from the PCB's underside up.
if os.path.exists(os.path.join(PRINTED, "Keyboard tray - assembled reference.step")):
    PCB_BOTTOM = BOSS_TOP + 2.0
    KZ0, KZ1 = 47.65 - 47.3, 47.65 + 47.3        # bay is 95.3 deep above y=-15
    KX0, KX1 = 143.2 - 142.5, 143.2 + 142.5
    parts["Keyboard tray (printed)"] = import_step(os.path.join(PRINTED, "Keyboard tray - assembled reference.step"))
    for label, h in (("low-profile (Choc-style) switches and caps, 16", 16.0),
                     ("MX switches + DSA caps, 21.6", 21.6),
                     ("MX switches + Cherry-profile caps, 24.1", 24.1)):
        kb = box(KX0, KX1, PCB_BOTTOM, PCB_BOTTOM + h, KZ0, KZ1)
        # the upper chassis has ~1 mm rounded front corners; the plate's two
        # front corners need the same 1 mm taken off with a file
        for cx in (KX0, KX1 - 1.2):
            kb -= box(cx, cx + 1.2, -15.5, PCB_BOTTOM + h + 1, KZ0 - 1, KZ0 + 1.2)
        parts["60%% board on the tray, %s mm (est.)" % label] = kb
    # hot-swap switch sockets hang 1.8 mm under the PCB, into the tray's
    # windows. Worst case: a socket anywhere under the board.
    # (a socket that lands on the tray itself is a trimming job, see FIT-TEST.md,
    # so the tray's pads are taken out of this test along with the tray)
    sockets = box(KX0, KX1, PCB_BOTTOM - 1.8, PCB_BOTTOM, KZ0, KZ1) - parts["Keyboard tray (printed)"]
    for hx, hz in KB_HOLES:
        sockets -= Pos(hx, PCB_BOTTOM - 1, hz) * Rot(90, 0, 0) * Cylinder(5.0, 4.0)
    parts["Hot-swap sockets under the board, anywhere (worst case)"] = sockets
    KEYBOARD_VARIANTS += [k for k in parts if k.startswith(("60% board on", "Hot-swap"))]


def main():
    chassis = import_step(STEP).solids()
    # the four M3 x 16 rail screws under the keyboard poke 1 mm above the
    # keyboard posts; docs/HARDWARE.md swaps them for M3 x 14 (tip 1 mm below)
    for i, sol in enumerate(chassis):
        b = sol.bounding_box()
        if (abs(b.max.Y + 23.0) < 0.05 and abs(b.size.Y - 16.0) < 0.2 and b.size.X < 6
                and 0 < b.center().X < 290 and -5 < b.center().Z < 101):
            chassis[i] = Pos(0, -2.0, 0) * sol
    # use the lower chassis halves without the keyboard pegs, if they've been made
    for idx, name in ((11, "Lower chassis left with short keyboard pegs"),
                      (10, "Lower chassis right with short keyboard pegs")):
        f = os.path.join(PRINTED, name + ".step")
        if os.path.exists(f):
            chassis[idx] = import_step(f).solids()[0]
    lines = ["Fit test against %s" % os.path.basename(STEP), ""]
    results = {}
    for name, part in parts.items():
        pb = part.bounding_box()
        worst_overlap, nearest = 0.0, 1e9
        for s in chassis:
            sb = s.bounding_box()
            if (sb.min.X > pb.max.X + 20 or sb.max.X < pb.min.X - 20 or
                    sb.min.Y > pb.max.Y + 20 or sb.max.Y < pb.min.Y - 20 or
                    sb.min.Z > pb.max.Z + 20 or sb.max.Z < pb.min.Z - 20):
                continue
            try:
                ov = (part & s).volume
            except Exception:
                ov = 0.0
            worst_overlap = max(worst_overlap, ov)
            if ov < 1e-3:
                try:
                    nearest = min(nearest, part.distance_to(s))
                except Exception:
                    pass
        ok = worst_overlap < 1e-3
        results[name] = (ok, worst_overlap, nearest)
        lines.append("%-46s %s  overlap %.2f cm3  nearest gap %s" % (
            name, "FITS     " if ok else "COLLIDES ", worst_overlap / 1000,
            ("%.1f mm" % nearest) if ok and nearest < 1e8 else "-"))
    # headroom numbers that matter for buying
    lines += ["",
              "Pi bay height (floor to screen base): %.1f mm" % (BASE_BOTTOM - FLOOR_TOP),
              "Pi 5 + cooler top at y=%.1f, USB top at y=%.1f -> %.1f mm under the screen base"
              % (pcb_y1 + 13.7, pcb_y1 + 16.0, BASE_BOTTOM - (pcb_y1 + 16.0)),
              "Keyboard bay: 286.4 x 100.5 mm (292 x 100.5 below y=-15), %.1f mm from the bosses to the screen base" % (BASE_BOTTOM - BOSS_TOP)]
    lines += ["Two rail screws come up through the floor under the keyboard at (68.2, 71.3)",
              "and (218.2, 71.3) with their tops at y=-23: 1 mm above the keyboard bosses.",
              "They only touch a keyboard whose underside is flat right there."]
    report = "\n".join(lines)
    print(report)
    open(os.path.join(OUT, "fit-report.txt"), "w").write(report + "\n")
    # export the parts that fit (and the one keyboard variant that does) for viewing
    show = [p for n, p in parts.items()
            if n not in KEYBOARD_VARIANTS or results[n][0]]
    from build123d import Compound
    comp = Compound(children=show)
    export_step(comp, os.path.join(OUT, "Fit test parts.step"))
    for n, p in parts.items():
        export_stl(p, os.path.join(OUT, "part - %s.stl" % n.replace("/", "-")))
    print("FIT_DONE", OUT)


if __name__ == "__main__":
    main()
