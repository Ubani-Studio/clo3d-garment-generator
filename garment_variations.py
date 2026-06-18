"""
CLO3D garment variation generator.

Define a list of variations (base garment, fabric, colour), run it once inside
CLO3D, and get a 3D snapshot plus an FBX for each one. Add a line to VARIANTS to
make another variation.

Usage
-----
1. Set OUT to an output folder.
2. In VARIANTS, point each entry's "base" at one of your CLO project files
   (.zprj) and "fabric" at a CLO fabric file (.zfab), and pick an RGB colour.
3. In CLO3D: Script > Script Editor, and run:
       exec(open(r"C:\\path\\to\\garment_variations.py").read())

Requirements
------------
CLO3D with the Python API enabled (the import_api / fabric_api / pattern_api /
utility_api / export_api modules are available inside CLO's Script Editor).

What it varies
--------------
Base garment, fabric, and colour. CLO's Python API has no call to add zips,
buttons, elastic, or lacing, so build those trims into a base garment once in
CLO's UI and point a variant's "base" at that block. This script then varies
material and colour over it.

License: MIT.
"""

import os
import import_api
import fabric_api
import pattern_api
import utility_api
import export_api

# ---------------------------------------------------------------------------
# EDIT THIS BLOCK with your own paths. Nothing else needs changing.
# ---------------------------------------------------------------------------
OUT = r"C:\path\to\output_folder"

# Each variation: a name, a base garment (.zprj), a fabric (.zfab), and an
# RGB colour with components from 0 to 1.
VARIANTS = [
    {"name": "v1_black",   "base": r"C:\path\to\garment.zprj", "fabric": r"C:\path\to\fabric.zfab", "color": (0.03, 0.03, 0.03)},
    {"name": "v2_oxblood", "base": r"C:\path\to\garment.zprj", "fabric": r"C:\path\to\fabric.zfab", "color": (0.18, 0.02, 0.04)},
    {"name": "v3_navy",    "base": r"C:\path\to\garment.zprj", "fabric": r"C:\path\to\fabric.zfab", "color": (0.02, 0.03, 0.10)},
]

SIMULATE_STEPS = 80
# ---------------------------------------------------------------------------


def make_variation(v):
    print("=== " + v["name"] + " ===")
    import_api.ImportFile(v["base"])

    fabric_index = fabric_api.AddFabric(v["fabric"])
    r, g, b = v["color"]
    for face in (0, 1):  # front and back
        try:
            fabric_api.SetFabricPBRMaterialBaseColor(fabric_index, face, r, g, b, 1.0)
        except Exception as e:
            print("  colour warning, face", face, ":", e)

    piece_count = pattern_api.GetPatternCount()
    for i in range(piece_count):
        try:
            fabric_api.AssignFabricToPattern(fabric_index, i, 0)
        except Exception as e:
            print("  assign warning, piece", i, ":", e)

    utility_api.Simulate(SIMULATE_STEPS)

    stem = os.path.join(OUT, v["name"])
    try:
        export_api.ExportSnapshot3D(stem + ".png")
        print("  snapshot saved")
    except Exception as e:
        print("  snapshot warning:", e)
    try:
        export_api.ExportFBX(stem + ".fbx", export_api.ImportExportOption())
        print("  fbx saved")
    except Exception as e:
        print("  fbx warning:", e)


def main():
    os.makedirs(OUT, exist_ok=True)
    for v in VARIANTS:
        try:
            make_variation(v)
        except Exception as e:
            print("VARIATION FAILED:", v["name"], ":", e)
    print("ALL DONE. Output in:", OUT)


main()
