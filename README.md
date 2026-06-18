# CLO3D garment variation generator

A small script that turns one base garment into many. Define a list of
variations (base, fabric, colour), run it once inside CLO3D, and get a 3D
snapshot plus an FBX for each. Add a line to make another.

## Requirements

- CLO3D with the Python API enabled (the `import_api`, `fabric_api`,
  `pattern_api`, `utility_api`, `export_api` modules available in the Script
  Editor).
- One or more CLO project files (`.zprj`) to use as bases.
- One or more CLO fabric files (`.zfab`).

## Use

1. Open `garment_variations.py` and edit the block at the top:
   - `OUT`: an output folder.
   - `VARIANTS`: for each entry set `base` (a `.zprj`), `fabric` (a `.zfab`), and
     a `color` as RGB from 0 to 1.
2. In CLO3D: `Script > Script Editor`, and run:

   ```python
   exec(open(r"C:\path\to\garment_variations.py").read())
   ```

3. Each variation is written to `OUT` as `<name>.png` and `<name>.fbx`.

## What it varies, and what it does not

It varies base garment, fabric, and colour. CLO's Python API has no call to add
zips, buttons, elastic, or lacing. Build those trims into a base garment once in
CLO's UI, save it as a `.zprj`, and point a variant's `base` at that block. The
script then generates material and colour variations over it.

## License

MIT. See `LICENSE`.
