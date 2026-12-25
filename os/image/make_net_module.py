# Generate the DFCD net module (v0, parametric) — a clamp-on pod for USB
# network adapters: a gigabit Ethernet adapter (RJ45 on the end wall) and a
# monitor-mode Wi-Fi adapter (antenna on an SMA bulkhead). Both plug into a
# rail USB port through a cable slot. Docs: os/upgrades/net-module/README.md.
#
# v0: the cut-outs are sized for common de-cased adapter boards. MEASURE YOUR
# boards (and the RJ45 jack) and edit the block below before printing.
#
#     pip install build123d
#     python3 os/image/make_net_module.py
#
# All dimensions mm.
import os

from build123d import (Align, Box, BuildPart, Cylinder, Locations, Mesher, Mode,
                       Pos, export_step, export_stl)

# ---- parameters (measure your parts!) ----
EXT_X, EXT_Y, EXT_Z = 104.0, 56.0, 34.0  # body outside (W x D x H)
WALL = 2.5
FLOOR = 2.5
LID_T = 3.0
RJ45_W, RJ45_H = 16.5, 14.0   # RJ45 jack opening on the +X end (jack face ~16 x 13.5)
RJ45_Y = -10.0                # jack offset from the centreline (towards -Y)
RJ45_Z = FLOOR + 1.5          # bottom of the opening above the floor
SMA_D = 6.5                   # SMA bulkhead (RP-SMA on most Wi-Fi adapters)
SMA_Y = 14.0                  # SMA offset from the centreline (towards +Y)
USB_W, USB_H = 13.0, 8.0      # USB cable slot on the -X end, to a rail USB port
VENT_W, VENT_L, VENT_N = 2.0, 30.0, 6     # lid vent slots (Wi-Fi chips run warm)
BOLT_SPACING = 30.0           # rail clamp bolt pattern (same as comms module)
BOLT_D = 3.4
INSET = 5.0
BOSS_D, PILOT_D = 8.0, 2.7
TIE_POSTS = [(-25.0, -10.0), (18.0, -10.0), (-25.0, 14.0), (18.0, 14.0)]  # cable-tie / board posts
POST_D, POST_H, POST_HOLE = 6.0, 5.0, 2.2

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTDIR = os.path.join(BASE, "hardware-custom", "Net module")
os.makedirs(OUTDIR, exist_ok=True)

corners = [(sx * (EXT_X / 2 - INSET), sy * (EXT_Y / 2 - INSET))
           for sx in (-1, 1) for sy in (-1, 1)]

with BuildPart() as body:
    Box(EXT_X, EXT_Y, EXT_Z, align=(Align.CENTER, Align.CENTER, Align.MIN))
    with Locations((0, 0, FLOOR)):
        Box(EXT_X - 2 * WALL, EXT_Y - 2 * WALL, EXT_Z,
            align=(Align.CENTER, Align.CENTER, Align.MIN), mode=Mode.SUBTRACT)
    for (bx, by) in corners:
        with Locations((bx, by, FLOOR)):
            Cylinder(BOSS_D / 2, EXT_Z - FLOOR, align=(Align.CENTER, Align.CENTER, Align.MIN))
            Cylinder(PILOT_D / 2, EXT_Z - FLOOR, align=(Align.CENTER, Align.CENTER, Align.MIN),
                     mode=Mode.SUBTRACT)
    # posts on the floor: screw a board down (M2 self-tap) or loop a cable tie
    for (px, py) in TIE_POSTS:
        with Locations((px, py, FLOOR)):
            Cylinder(POST_D / 2, POST_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
            Cylinder(POST_HOLE / 2, POST_H, align=(Align.CENTER, Align.CENTER, Align.MIN),
                     mode=Mode.SUBTRACT)
    # +X end: RJ45 opening and SMA hole
    with Locations(Pos(EXT_X / 2, RJ45_Y, RJ45_Z)):
        Box(WALL * 3, RJ45_W, RJ45_H, align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT)
    with Locations(Pos(EXT_X / 2, SMA_Y, EXT_Z / 2 + 2)):
        Cylinder(SMA_D / 2, WALL * 3, rotation=(0, 90, 0), mode=Mode.SUBTRACT)
    # -X end: USB cable slot
    with Locations(Pos(-EXT_X / 2, 0, FLOOR + 3)):
        Box(WALL * 3, USB_W, USB_H, align=(Align.CENTER, Align.CENTER, Align.MIN),
            mode=Mode.SUBTRACT)
    for dx in (-BOLT_SPACING / 2, BOLT_SPACING / 2):
        with Locations((dx, 0, 0)):
            Cylinder(BOLT_D / 2, FLOOR * 3, mode=Mode.SUBTRACT)

with BuildPart() as lid:
    Box(EXT_X, EXT_Y, LID_T, align=(Align.CENTER, Align.CENTER, Align.MIN))
    for (bx, by) in corners:
        with Locations((bx, by, 0)):
            Cylinder(BOLT_D / 2, LID_T * 3, mode=Mode.SUBTRACT)
    pitch = 5.0
    start = -pitch * (VENT_N - 1) / 2
    for i in range(VENT_N):
        with Locations((start + i * pitch, 0, 0)):
            Box(VENT_W, VENT_L, LID_T * 3, mode=Mode.SUBTRACT)

for part, name in ((body.part, "Net module body"), (lid.part, "Net module lid")):
    export_step(part, os.path.join(OUTDIR, name + ".step"))
    export_stl(part, os.path.join(OUTDIR, name + ".stl"))
    mesher = Mesher()
    mesher.add_shape(part)
    mesher.write(os.path.join(OUTDIR, name + ".3mf"))
    bb = part.bounding_box()
    print("%-16s %.1f x %.1f x %.1f  solids=%d valid=%s  volume=%.1f cm3"
          % (name, bb.size.X, bb.size.Y, bb.size.Z, len(part.solids()),
             part.is_valid, part.volume / 1000.0))
print("NET_DONE %s" % OUTDIR)
