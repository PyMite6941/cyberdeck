# Pull the screws, pins and connectors out of the upstream DFCD models, count
# them, and save one 3D model of each kind; also model the extra hardware this
# repo adds (Pi standoffs, regulator mount plate).
#
#     pip install build123d
#     python3 os/image/make_hardware.py            # all five upstream modules
#     python3 os/image/make_hardware.py --extras   # only our added parts
#
# Writes hardware-custom/Hardware/ : one STEP + STL per kind, counts.json.
# The shopping table in docs/HARDWARE.md is written from counts.json.
import json
import os
import sys

from build123d import (Box, Cylinder, Pos, RegularPolygon, export_step, export_stl,
                       extrude, import_step)

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STEPS = os.environ.get("DFCD_STEPS", os.path.join(ROOT, "hardware", "DFCD STEP files"))
OUT = os.path.join(ROOT, "hardware-custom", "Hardware")
os.makedirs(OUT, exist_ok=True)

MODULES = {
    "Central unit": "Central unit.step",
    "Battery module": "Battery module compact v29.step",
    "Trackball module": "Trackball unit marble compatible v29.step",
    "Scroll module": "Scroll module v48.step",
    "External connector module": "External connector module.step",
}

# Kinds of hardware, matched by the sorted bounding box of the modelled part
# (mm) and its volume (cm3). What each one is was read from its geometry
# (thread radius, head shape) and the upstream wiki's build guide. The
# picatinny clamps' M3 x 35 screws aren't modelled upstream; the wiki gives them.
KINDS = [
    ("M3 x 16 countersunk screw", (5.5, 5.5, 16.0), 0.12),
    ("M3 x 6 countersunk screw", (5.5, 5.5, 5.5), 0.05),
    ("M6 x 16 button-head screw (side rails)", (10.5, 10.5, 18.3), 0.6),
    ("10.7 x 4 mm countersunk ring for M3 (under the bottom rails)", (4.0, 10.7, 10.7), 0.32),
    ("0B self-locking connector, panel socket", (4.9, 11.6, 16.1), 0.65),
    ("M2 x 6 button-head screw", (3.5, 3.5, 7.3), 0.03),
    ("Screen release pin, 4 x 20 mm (cut from an M4 screw or rod)", (4.0, 4.0, 20.0), 0.25),
    ("8 mm steel rod, 189 mm (screen slide)", (8.1, 8.1, 189.2), 9.72),
]


def classify(solid):
    bb = solid.bounding_box()
    s = tuple(sorted(round(v, 1) for v in (bb.size.X, bb.size.Y, bb.size.Z)))
    vol = round(solid.volume / 1000, 2)
    for name, size, v in KINDS:
        if all(abs(a - b) <= 0.15 for a, b in zip(s, size)) and abs(vol - v) <= 0.02:
            return name
    return None


def safe(name):
    return name.split("(")[0].strip().replace(",", "").replace("/", "-")


def scan(modules):
    path = os.path.join(OUT, "counts.json")
    counts = json.load(open(path)) if os.path.exists(path) else {}
    for mod in modules:
        solids = import_step(os.path.join(STEPS, MODULES[mod])).solids()
        c = {}
        for s in solids:
            k = classify(s)
            if not k:
                continue
            c[k] = c.get(k, 0) + 1
            f = os.path.join(OUT, safe(k) + ".step")
            if not os.path.exists(f):           # one model per kind, as modelled upstream
                bb = s.bounding_box()
                centred = Pos(-bb.center().X, -bb.center().Y, -bb.center().Z) * s
                export_step(centred, f)
                export_stl(centred, f[:-5] + ".stl")
        counts[mod] = c
        print(mod, c)
        json.dump(counts, open(path, "w"), indent=1)


def extras():
    """Hardware this repo adds that the upstream models don't have."""
    # M2.5 x 8 hex standoff (female-female), 5 mm across flats
    standoff = extrude(RegularPolygon(5.0 / 1.732, 6), 8.0) - Cylinder(1.25, 20)
    export_step(standoff, os.path.join(OUT, "M2.5 x 8 standoff.step"))
    export_stl(standoff, os.path.join(OUT, "M2.5 x 8 standoff.stl"))
    # Printable mount plate for the Pololu 5 V regulator: sits on the four M3
    # holes of the right-hand bay (64 x 67.5 mm pattern), 25.8 mm pocket for the
    # 25.4 mm board and two zip-tie slots (the board's hole positions aren't
    # published, so it isn't screwed down).
    plate = Pos(0, 0, 1.5) * Box(76, 80, 3)
    for sx in (-32, 32):
        for sz in (-33.75, 33.75):
            plate -= Pos(sx, sz, 0) * Cylinder(1.7, 10)
    plate -= Pos(0, 0, 2.25) * Box(25.8, 25.8, 1.6)
    for sz in (-16, 16):
        plate -= Pos(0, sz, 0) * Box(20, 3.2, 10)       # zip-tie slots either side
    export_step(plate, os.path.join(OUT, "Regulator mount plate (print).step"))
    export_stl(plate, os.path.join(OUT, "Regulator mount plate (print).stl"))
    print("extras done")


if __name__ == "__main__":
    if "--extras" in sys.argv:
        extras()
    else:
        mods = [a for a in sys.argv[1:] if a in MODULES] or list(MODULES)
        scan(mods)
        extras()
