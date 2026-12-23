# The Model

The whole of [design 2](../designs/2-box.md) as code: every printed part, with the bought parts around them. Made with [build123d](https://build123d.readthedocs.io). **Nothing has been printed yet.**

| File | What it does |
|---|---|
| [vo2max.py](vo2max.py) | Draws everything. Sizes are named at the top. Writes [stl/](stl) for printing and [step/](step) for other CAD programs |
| [check.py](check.py) | Looks for overlaps, leaks in the mesh and parts too big for a 256 mm bed |
| [screen.py](screen.py) | Draws the example screen. The figures are made up |
| [render.py](render.py) | Makes the pictures in [media/renders](../media/renders), using Blender |

```sh
uv run --with build123d python cad/vo2max.py                                                             # about 20 seconds
uv run --with trimesh --with manifold3d --with scipy --with networkx python cad/check.py                 # about 15 seconds
uv run --with pillow python cad/screen.py
blender -b --factory-startup --python-exit-code 1 -P cad/render.py -- all --samples 160                  # about 40 seconds a picture
```

The first run downloads the box maker's own model. It is not stored here.

## Measure Before Printing

These came from published sizes. Change the number at the top of `vo2max.py` if yours differs.

| Part | Drawn as |
|---|---|
| Hose cuff | 35.0 mm. Print rings at 34.8, 35.0 and 35.2 mm and try them |
| Brass inserts | 4.0 mm hole for M3, 5.6 mm for M4 |
| Computer board | 49 × 35 mm, pillars at 43 × 29 mm |
| Small sensor boards | Drawn from common versions. Cheap boards vary |
| Oxygen cell | M16 × 1 thread |

## Not Drawn Yet

- The shroud from the mask's outlet valves to the hose. It needs the real mask.
- The test pot for stage 1.
- An adapter for the thermal CO₂ sensor.
