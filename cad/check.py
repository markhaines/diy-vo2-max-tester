"""Check the model: nothing overlaps, and every printed part is one sealed body that fits a 256 mm bed.

Usage: uv run --with trimesh --with manifold3d --with scipy --with networkx python cad/check.py
"""
import itertools
import pathlib
import sys
from concurrent.futures import ThreadPoolExecutor

import manifold3d
import numpy as np
import trimesh

HERE = pathlib.Path(__file__).parent


def meant(a, b):
    """Overlaps that belong there: a screw in its insert, a tube on its barb, a squeezed seal."""
    has = lambda *keys: any(k in p for p in (a, b) for k in keys)
    return (has("screw") and has("ring", "cartridge", "tray", "nut", "foot", "usb") or has("oring", "seal", "foam")
            or has("tube") and has("stub", "sensor") or {a, b} in ({"drain_body", "drain_nut"}, {"cell_plug", "oxygen_cell"}))


def solid(path):
    m = trimesh.load_mesh(path)
    try:
        return manifold3d.Manifold(manifold3d.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
    except manifold3d.ManifoldError:
        return None


def main():
    bad = []
    for f in sorted((HERE / "stl").glob("*.stl")):
        m = trimesh.load_mesh(f)
        bodies = m.body_count
        ok = m.is_watertight and max(m.extents) <= 256 and (bodies == 1 or f.stem == "pod_lettering")
        print(f"{f.stem:20} {'ok' if ok else 'BAD'}  sealed {m.is_watertight}  bodies {bodies}  size {m.extents.round(1)}")
        bad += [] if ok else [f.stem]
    box = {f.stem: trimesh.load_mesh(f).bounds for f in (HERE / "build").glob("*.stl")}
    near = [(a, b) for a, b in itertools.combinations(sorted(box), 2)
            if (box[a][0] < box[b][1]).all() and (box[b][0] < box[a][1]).all() and not meant(a, b)]
    with ThreadPoolExecutor(8) as pool:
        body = dict(zip(box, pool.map(lambda n: solid(HERE / "build" / f"{n}.stl"), box)))
        for n in [n for n in box if body[n] is None]:
            print(f"NOT SEALED {n}")
            bad.append(n)
        near = [p for p in near if body[p[0]] and body[p[1]]]
        for (a, b), hit in zip(near, pool.map(lambda p: body[p[0]] ^ body[p[1]], near)):
            if hit.volume() > 1:
                print(f"OVERLAP {a} / {b}: {hit.volume():.1f} mm3, in {np.round(hit.bounding_box(), 1)}")
                bad.append((a, b))
    print(f"{len(near)} neighbouring pairs tested, {len(bad)} problems")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
