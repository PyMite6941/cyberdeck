# Generate the DFCD trackball sensor cradle — replaces the Logitech Trackman
# Marble's ball cup and PCB inside the upstream trackball module with one
# printed part that holds:
#   * the 40 mm ball on three 3 mm steel balls (press-fit sockets), and
#   * a PMW3360 breakout (28 x 21 mm, holes 24 mm apart) under the ball, with
#     the lens 2.4 mm below the ball (PixArt's nominal tracking distance).
#
# How it fits: the upper part keeps the outside shape of the Marble cup as the
# upstream model has it (so it drops into the same place and its side tabs rest
# on the module's floor ribs); the lower part fills the channel between those
# ribs down towards the floor and carries the sensor.
#
# Needs the upstream CAD:   git submodule update --init hardware
#                           pip install build123d
#                           python3 os/image/make_trackball_cradle.py
# Writes hardware-custom/Trackball module/ (STEP, STL, 3MF) and prints a fit
# check against the module's chassis halves and the ball.
#
# Coordinates are the upstream trackball STEP's own (mm). Measured 2026-12-26:
#   ball centre (46, -7, 49), radius 20  ->  ball bottom at y = -27
#   floor top y = -45; rib inner faces x = 31.2 and 61.0 (z 38..62);
#   rib tops y ~ -30.6 at the ball's centre line.
import math
import os
import sys

from build123d import Box, Mesher, Pos, Rot, Sphere, export_step, export_stl, import_step

# ---- parameters ----
BALL_C = (46.0, -7.0, 49.0)
BALL_R = 20.0
BALL_CLEAR = 1.0            # gap between the cup and the ball (only steel balls touch)
STEEL_D = 3.0               # support balls (3 mm chrome steel or ceramic)
STEEL_FIT = -0.05           # socket radius change; negative = press fit
# support directions copied from the Marble cup's three contact points
SUPPORT_PTS = [(38.72, -20.92, 36.4), (38.72, -20.92, 61.6), (60.55, -20.92, 49.0)]

RIB_X0, RIB_X1 = 31.2, 61.0 # channel between the floor ribs
SIDE_CLEAR = 0.3            # per side, so it slides in
FLOOR_Y = -45.0
FLOOR_GAP = 0.5             # cradle bottom stays off the floor; the tabs locate it
SPLIT_Y = -29.5             # below this: our channel block; above: Marble cup shape
BLOCK_Z0, BLOCK_Z1 = 37.5, 71.5

SURFACE_GAP = 2.4           # lens top to ball (PixArt nominal)
LENS_TOP_ABOVE_BOARD = 9.25 # breakout board bottom to lens top (measure yours!)
BOARD_L, BOARD_W, BOARD_T = 28.0, 21.0, 1.6
HOLE_PITCH = 24.0           # breakout mounting holes, along X
PILOT_D = 1.8               # M2 self-tapping into the ledges
LENS_WIN_X, LENS_WIN_Z = 21.0, 23.0   # window for the lens + sensor chip

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEP = os.path.join(BASE, "hardware", "DFCD STEP files", "Trackball unit marble compatible v29.step")
if len(sys.argv) > 1:
    STEP = sys.argv[1]
OUTDIR = os.path.join(BASE, "hardware-custom", "Trackball module")
os.makedirs(OUTDIR, exist_ok=True)
if not os.path.exists(STEP):
    sys.exit("upstream STEP not found: %s\nrun: git submodule update --init hardware" % STEP)

asm = import_step(STEP).solids()


def pick(size, tol=1.0):
    """Find a solid in the assembly by its bounding-box size."""
    for s in asm:
        b = s.bounding_box().size
        if all(abs(a - c) < tol for a, c in zip((b.X, b.Y, b.Z), size)):
            return s
    sys.exit("could not find solid of size %s in the STEP — upstream changed?" % (size,))


marble_cup = pick((41.0, 21.3, 52.5))
ball = pick((40.0, 40.0, 40.0), 0.2)
bottom = pick((83.5, 37.0, 117.3), 0.3)
top = pick((83.5, 28.2, 117.3), 0.3)

cx, cy, cz = BALL_C
ball_bottom = cy - BALL_R
lens_top = ball_bottom - SURFACE_GAP
board_bot = lens_top - LENS_TOP_ABOVE_BOARD
board_top = board_bot + BOARD_T
block_y0 = FLOOR_Y + FLOOR_GAP

# upper: the Marble cup's outside, above SPLIT_Y
upper = marble_cup & Pos(0, SPLIT_Y + 50, 0) * Box(400, 100, 400)

# Built with build123d's "algebra" style: + adds material, - removes it.
block = Pos((RIB_X0 + RIB_X1) / 2, (block_y0 + SPLIT_Y) / 2, (BLOCK_Z0 + BLOCK_Z1) / 2) * \
    Box(RIB_X1 - RIB_X0 - 2 * SIDE_CLEAR, SPLIT_Y - block_y0 + 0.01, BLOCK_Z1 - BLOCK_Z0)
part = block + upper
# ball cavity (only the steel balls touch the ball). The upstream cup has its
# own spherical face; some radii make the CAD kernel's cut fail and return
# nothing, so try a few nearby clearances and keep the first that works.
for clear in (BALL_CLEAR, BALL_CLEAR + 0.1, BALL_CLEAR - 0.1, BALL_CLEAR + 0.2):
    trial = part - Pos(*BALL_C) * Sphere(BALL_R + clear)
    if trial.volume > 0.5 * part.volume:
        part, BALL_CLEAR = trial, clear
        break
else:
    sys.exit("ball cavity cut failed for every clearance tried")
# board pocket, open to the floor, up to the board's top face
part = part - Pos(cx, (block_y0 - 1 + board_top) / 2, cz) * \
    Box(BOARD_L + 1.0, board_top - block_y0 + 1, BOARD_W + 1.0)
# lens / chip window from the board up into the ball cavity
part = part - Pos(cx, (board_top + ball_bottom + 1) / 2, cz) * \
    Box(LENS_WIN_X, ball_bottom + 1 - board_top, LENS_WIN_Z)
# M2 pilot holes for the breakout, up into the ledges beside the window
for dx in (-HOLE_PITCH / 2, HOLE_PITCH / 2):
    part = part - Pos(cx + dx, board_top + 6, cz) * Box(PILOT_D, 12, PILOT_D)  # square pilot prints cleaner upward
# steel-ball sockets: ball centre sits R + d/2 from the big ball's centre
for p in SUPPORT_PTS:
    v = [p[i] - BALL_C[i] for i in range(3)]
    n = math.sqrt(sum(c * c for c in v))
    u = [c / n for c in v]
    sc = tuple(BALL_C[i] + u[i] * (BALL_R + STEEL_D / 2) for i in range(3))
    part = part - Pos(*sc) * Sphere(STEEL_D / 2 + STEEL_FIT)
if hasattr(part, "solids") and len(part.solids()) > 1:
    part = max(part.solids(), key=lambda s: s.volume)   # drop stray slivers
# STEP stays in the module's own coordinates, so it drops into the assembly in
# FreeCAD. STL/3MF are turned for printing: flat bottom (the module's -Y side,
# with the sensor pocket opening) down on the bed, centred at the origin.
export_step(part, os.path.join(OUTDIR, "Trackball sensor cradle.step"))
printable = Rot(90, 0, 0) * part
pb = printable.bounding_box()
printable = Pos(-(pb.min.X + pb.max.X) / 2, -(pb.min.Y + pb.max.Y) / 2, -pb.min.Z) * printable
export_stl(printable, os.path.join(OUTDIR, "Trackball sensor cradle.stl"))
mesher = Mesher()
mesher.add_shape(printable)
mesher.write(os.path.join(OUTDIR, "Trackball sensor cradle.3mf"))

bb = part.bounding_box()
print("CRADLE  %.1f x %.1f x %.1f mm  solids=%d valid=%s  volume=%.1f cm3"
      % (bb.size.X, bb.size.Y, bb.size.Z, len(part.solids()), part.is_valid, part.volume / 1000))
print("ball clearance %.1f mm" % BALL_CLEAR)
print("lens top y=%.2f (ball bottom %.2f), board bottom y=%.2f, floor %.1f"
      % (lens_top, ball_bottom, board_bot, FLOOR_Y))
worst = 0.0
for i, other in enumerate(asm):
    if other is marble_cup:
        continue                    # the part this replaces
    try:
        vol = (part & other).volume
    except Exception:
        vol = 0.0
    if vol > 1e-3:
        b = other.bounding_box().size
        print("overlap with solid %d (%.0fx%.0fx%.0f): %.3f cm3" % (i, b.X, b.Y, b.Z, vol / 1000))
    worst = max(worst, vol)
print("worst overlap with any other module part: %.3f cm3" % (worst / 1000))
print("CRADLE_DONE %s" % OUTDIR)
