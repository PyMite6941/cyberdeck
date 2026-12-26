# Generate the DFCD camera module (v1, parametric) — a clamp-on pod for a
# USB (UVC) camera board, with a sliding privacy shutter over the lens.
#
# Why USB: the deck's rails carry USB, so a USB camera is hot-swappable like
# every other module and needs no driver (UVC is built into Linux). The Pi's
# own CSI camera ports are covered in os/upgrades/camera-module/README.md.
#
# Fits the common square USB camera boards with an M12 lens holder:
#   32 x 32 mm board, M2 holes on a 28 mm square (default), or
#   38 x 38 mm board, holes on a 34 mm square (set BOARD/HOLE_PITCH below).
#
#     pip install build123d
#     python3 os/image/make_camera_module.py
#
# Writes hardware-custom/Camera module/: body, lid (camera mounts to its
# underside, lens looks out through it) and shutter. All dimensions mm.
import os

from build123d import Box, Cylinder, Mesher, Pos, Rot, export_step, export_stl

# ---- parameters ----
BOARD = 32.0                # camera board width (square)
HOLE_PITCH = 28.0           # board mounting holes (square pattern)
LENS_HOLE_D = 16.0          # M12 lens barrel is ~14 mm; 16 leaves room to focus it
EXT = 48.0                  # pod outside, square
EXT_Z = 26.0                # pod body height (board + USB plug + cable bend)
WALL, FLOOR, LID_T = 2.5, 2.5, 3.0
LENS_H = 20.0              # board face to lens tip for a typical M12 holder + lens
STANDOFF_D, PILOT_D = 5.0, 1.8                     # board posts under the lid (M2 self-tap)
# posts long enough that the lens tip sits 0.5 mm below the lid top, so the
# shutter can slide over it; turning the lens to focus moves it a little
STANDOFF_H = LENS_H - LID_T + 0.5
USB_W, USB_H = 12.0, 7.0    # cable slot in one side wall
BOLT_SPACING, BOLT_D = 30.0, 3.4                   # rail clamp, same as the other pods
INSET, BOSS_D, BOSS_PILOT = 5.0, 8.0, 2.7
# shutter: a plate sliding in a groove on top of the lid
SH_W, SH_L, SH_T = 22.0, 48.0, 1.6                 # shutter plate
RAIL_H, RAIL_W, LIP = 3.2, 3.0, 1.5                # groove rails (overhanging lip holds it)
CLEAR = 0.3                                        # sliding clearance

OUTDIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))), "hardware-custom", "Camera module")
os.makedirs(OUTDIR, exist_ok=True)

corners = [(sx * (EXT / 2 - INSET), sy * (EXT / 2 - INSET)) for sx in (-1, 1) for sy in (-1, 1)]

# ---- body: open-top box, floor bolts to the rail clamp ----
body = Pos(0, 0, EXT_Z / 2) * Box(EXT, EXT, EXT_Z)
body -= Pos(0, 0, FLOOR + EXT_Z / 2) * Box(EXT - 2 * WALL, EXT - 2 * WALL, EXT_Z)
for (bx, by) in corners:
    body += Pos(bx, by, FLOOR + (EXT_Z - FLOOR) / 2) * Cylinder(BOSS_D / 2, EXT_Z - FLOOR)
    body -= Pos(bx, by, FLOOR + (EXT_Z - FLOOR) / 2) * Cylinder(BOSS_PILOT / 2, EXT_Z - FLOOR)
body -= Pos(-EXT / 2, 0, FLOOR + 2 + USB_H / 2) * Box(WALL * 3, USB_W, USB_H)   # USB cable slot
for dx in (-BOLT_SPACING / 2, BOLT_SPACING / 2):
    body -= Pos(dx, 0, 0) * Cylinder(BOLT_D / 2, FLOOR * 3)

# ---- lid: lens hole, board standoffs underneath, shutter groove on top ----
lid = Pos(0, 0, LID_T / 2) * Box(EXT, EXT, LID_T)
for (bx, by) in corners:
    lid -= Pos(bx, by, 0) * Cylinder(3.4 / 2, LID_T * 3)
# standoffs hang below the lid (lid is printed upside down, so they print upward)
h = HOLE_PITCH / 2
for (px, py) in [(-h, -h), (-h, h), (h, -h), (h, h)]:
    lid += Pos(px, py, -STANDOFF_H / 2) * Cylinder(STANDOFF_D / 2, STANDOFF_H)
    lid -= Pos(px, py, -STANDOFF_H / 2) * Cylinder(PILOT_D / 2, STANDOFF_H + 0.01)
lid -= Cylinder(LENS_HOLE_D / 2, LID_T * 3)
# groove rails along Y on top of the lid; the lip overhangs the shutter's edges
gap = SH_W + 2 * CLEAR
for side in (-1, 1):
    x_rail = side * (gap / 2 + RAIL_W / 2)
    lid += Pos(x_rail, 0, LID_T + RAIL_H / 2) * Box(RAIL_W, EXT, RAIL_H)
    lid += Pos(side * (gap / 2 + RAIL_W / 2 - LIP / 2), 0, LID_T + RAIL_H - 0.6) * Box(RAIL_W + LIP, EXT, 1.2)
# end stop at +Y so the shutter can't slide out that way
lid += Pos(0, EXT / 2 - 1.5, LID_T + 0.8) * Box(gap, 3.0, 1.6)

# ---- shutter: plate with a finger ridge; slides between open and closed ----
shutter = Pos(0, 0, SH_T / 2) * Box(SH_W, SH_L, SH_T)
shutter += Pos(0, -SH_L / 2 + 1.5, SH_T + 1.5) * Box(SH_W - 4, 2.0, 3.0)      # finger ridge
# window in the shutter, near the finger-ridge end. Pushed in against the end
# stop = closed (solid plate over the lens). Pulled out ~16 mm = open (window over
# the lens; the ridge end hangs past the lid, the rails still hold 28 mm of it).
WINDOW_Y = -13.0
shutter -= Pos(0, WINDOW_Y, 0) * Box(LENS_HOLE_D, LENS_HOLE_D, SH_T * 3)

for part, name in ((body, "Camera module body"), (lid, "Camera module lid"),
                   (shutter, "Camera module shutter")):
    export_step(part, os.path.join(OUTDIR, name + ".step"))
    export_stl(part, os.path.join(OUTDIR, name + ".stl"))
    mesher = Mesher()
    mesher.add_shape(part)
    mesher.write(os.path.join(OUTDIR, name + ".3mf"))
    bb = part.bounding_box()
    print("%-22s %.1f x %.1f x %.1f  solids=%d valid=%s  volume=%.1f cm3"
          % (name, bb.size.X, bb.size.Y, bb.size.Z, len(part.solids()), part.is_valid,
             part.volume / 1000))
# sanity checks on the slide
lip_bottom = LID_T + RAIL_H - 1.2
assert lip_bottom - (LID_T + SH_T) >= 0.3, "shutter would jam under the lip"
assert SH_W / 2 - 2 < gap / 2 - LIP, "finger ridge would hit the lip"
closed_c = EXT / 2 - 3.0 - SH_L / 2
assert abs(closed_c + WINDOW_Y) >= LENS_HOLE_D, "closed shutter would not cover the lens"
assert abs(WINDOW_Y) + LENS_HOLE_D / 2 <= SH_L / 2 - 1.5, "window too near the shutter end"
print("shutter: closed when pushed in; open when pulled out %.1f mm"
      % abs(closed_c + WINDOW_Y))
print("CAMERA_DONE %s" % OUTDIR)
