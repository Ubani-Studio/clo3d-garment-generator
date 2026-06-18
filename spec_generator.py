"""
CLO3D spec-driven garment generator.

Reads a JSON spec (a named library of blocks, fabrics and colours, plus a list
of garments that reference them) and builds each garment in CLO3D: a snapshot
plus an FBX per entry. The spec is the bridge format, a design tool (boards,
a config UI, an agent) emits the spec, this runs it.

Set SPEC_PATH below, then in CLO3D run:
    exec(open(r"C:\\path\\to\\spec_generator.py").read())

Spec shape (see example_spec.json):
{
  "output": "C:\\out",
  "simulate_steps": 80,
  "library": {
    "blocks":  { "asym_skirt": "C:\\...\\skirt.zprj" },
    "fabrics": { "lambskin":  "C:\\...\\leather.zfab" },
    "colors":  { "black": [0.03, 0.03, 0.03], "oxblood": [0.18, 0.02, 0.04] }
  },
  "garments": [
    { "name": "skirt_black", "block": "asym_skirt", "fabric": "lambskin", "color": "black" }
  ]
}
A garment's block/fabric/color may be a library name or a literal path/RGB.

License: MIT.
"""

import os
import json
import import_api
import fabric_api
import pattern_api
import utility_api
import export_api

SPEC_PATH = r"C:\path\to\spec.json"


def build(spec):
    lib = spec.get("library", {})
    blocks = lib.get("blocks", {})
    fabrics = lib.get("fabrics", {})
    colors = lib.get("colors", {})
    out = spec.get("output", os.getcwd())
    steps = spec.get("simulate_steps", 80)
    os.makedirs(out, exist_ok=True)

    for gm in spec.get("garments", []):
        name = gm["name"]
        base = blocks.get(gm["block"], gm["block"])
        fab = fabrics.get(gm["fabric"], gm["fabric"])
        col = colors.get(gm["color"], gm["color"])
        print("=== " + name + " ===")

        import_api.ImportFile(base)
        fi = fabric_api.AddFabric(fab)
        cr, cg, cb = col
        for face in (0, 1):
            try:
                fabric_api.SetFabricPBRMaterialBaseColor(fi, face, cr, cg, cb, 1.0)
            except Exception as e:
                print("  colour warn", face, ":", e)
        for i in range(pattern_api.GetPatternCount()):
            try:
                fabric_api.AssignFabricToPattern(fi, i, 0)
            except Exception as e:
                print("  assign warn", i, ":", e)
        utility_api.Simulate(steps)

        stem = os.path.join(out, name)
        try:
            export_api.ExportSnapshot3D(stem + ".png")
            print("  snapshot ok")
        except Exception as e:
            print("  snapshot warn:", e)
        try:
            export_api.ExportOBJ(stem + ".obj")
            export_api.ExportZPac(stem + ".zpac")
            print("  obj + zpac ok")
        except Exception as e:
            print("  export warn:", e)


with open(SPEC_PATH, "r") as f:
    build(json.load(f))
print("ALL DONE")
