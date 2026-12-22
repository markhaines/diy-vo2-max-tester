"""Render the model that vo2max.py wrote. Hose, lighting and materials are made here; all else is the CAD geometry.

Usage: uv run --with pillow python cad/screen.py, then
blender -b --factory-startup --python-exit-code 1 -P cad/render.py -- SHOT [SHOT ...] [--samples 32] [--scale 50]
"""
import argparse
import json
import math
import pathlib
import sys

import bpy
from mathutils import Matrix, Vector

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "media" / "renders"
S = 0.01                                    # 1 Blender unit = 100 mm

ap = argparse.ArgumentParser()
ap.add_argument("shots", nargs="+")
ap.add_argument("--samples", type=int, default=320)
ap.add_argument("--scale", type=int, default=100)
ap.add_argument("--painted", action="store_true", help="box sprayed graphite, RAL 7024")
ap.add_argument("--out", type=pathlib.Path, default=OUT)
args = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
MATERIAL_OF = json.loads((HERE / "build" / "materials.json").read_text())


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1,)


def material(name, colour, rough=0.5, metal=0.0, grain=0.0, layers=0.0, glow=0.0, clear=None, tint=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb(colour)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if glow:
        b.inputs["Emission Color"].default_value = srgb(colour)
        b.inputs["Emission Strength"].default_value = glow
    if grain or layers:
        co = nt.nodes.new("ShaderNodeTexCoord")
        bump = nt.nodes.new("ShaderNodeBump")
        if layers:                          # printed layers, 0.2 mm
            t = nt.nodes.new("ShaderNodeTexWave")
            t.bands_direction = "Z"
            t.inputs["Scale"].default_value = 0.314 / (0.2 * S)
            t.inputs["Distortion"].default_value = 0.6
            bump.inputs["Strength"].default_value = layers
        else:
            t = nt.nodes.new("ShaderNodeTexNoise")
            t.inputs["Scale"].default_value = 260
            bump.inputs["Strength"].default_value = grain
        bump.inputs["Distance"].default_value = 0.002
        nt.links.new(co.outputs["Object"], t.inputs["Vector"])
        nt.links.new(t.outputs[0], bump.inputs["Height"])
        nt.links.new(bump.outputs[0], b.inputs["Normal"])
    if clear is not None:                   # clear plastics: glass to the camera, tinted air to shadow rays
        b.inputs["Transmission Weight"].default_value = clear
        b.inputs["IOR"].default_value = 1.45
        path = nt.nodes.new("ShaderNodeLightPath")
        thin = nt.nodes.new("ShaderNodeBsdfTransparent")
        thin.inputs["Color"].default_value = (1 - tint,) * 3 + (1,)
        mix = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(path.outputs["Is Shadow Ray"], mix.inputs[0])
        nt.links.new(b.outputs[0], mix.inputs[1])
        nt.links.new(thin.outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], nt.nodes["Material Output"].inputs[0])
    return m


def screen_material():
    """The picture on the screen: example figures, not a real test."""
    m = bpy.data.materials.new("screen")
    m.use_nodes = True
    nt = m.node_tree
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(HERE / "screen.png"))
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0, 0, 0, 1)
    b.inputs["Emission Strength"].default_value = 1.5
    nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"])
    return m


def lay_flat(me):
    """Spread the picture over the screen, which slopes up towards the back."""
    lo, hi = (Vector(f(v.co[i] for v in me.vertices) for i in range(3)) for f in (min, max))
    uv = me.uv_layers.new().data
    for loop in me.loops:
        c = me.vertices[loop.vertex_index].co
        uv[loop.index].uv = ((c.x - lo.x) / (hi.x - lo.x), (c.y - lo.y) / (hi.y - lo.y))


MATS = {}


def build_materials():
    MATS.update({
        "shell": material("shell", "4A4E54" if args.painted else "CBD0CC", 0.42, grain=0.10),
        "graphite": material("graphite", "3B3E43", 0.58, layers=0.22),
        "lime": material("lime", "B4F000", 0.42, layers=0.12),
        "clear": material("clear", "FAFDFF", 0.02, clear=1.0, tint=0.06),
        "hose": material("hose", "E9EEF2", 0.10, clear=0.96, tint=0.15),
        "silicone": material("silicone", "EEF2F5", 0.22, clear=0.9, tint=0.2),
        "frosted": material("frosted", "EDF1F4", 0.38, clear=0.80, tint=0.35),
        "rubber": material("rubber", "141517", 0.75),
        "black_steel": material("black_steel", "17181A", 0.30, metal=0.85),
        "black_plastic": material("black_plastic", "1B1C1E", 0.45),
        "white_plastic": material("white_plastic", "E6E7E3", 0.40),
        "brass": material("brass", "C9A24B", 0.25, metal=1.0),
        "pcb_green": material("pcb_green", "1F6B3A", 0.40),
        "pcb_blue": material("pcb_blue", "1E4E8C", 0.40),
        "pcb_black": material("pcb_black", "1C1D22", 0.38),
        "resistor": material("resistor", "7FA9B8", 0.45),
        "fan_frame": material("fan_frame", "1B1D20", 0.45),
        "fan_blade": material("fan_blade", "2A2D31", 0.35),
        "glow": material("glow", "C6FF1A", 0.3, glow=3.0),
        "steel": material("steel", "B9BCC0", 0.28, metal=1.0),
        "battery": material("battery", "B8BDC4", 0.34, metal=0.6),
        "screen": screen_material(),
        "backdrop": material("backdrop", "DDE1E7", 0.85),
    })


def smooth(ob, angle=32):
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bpy.ops.object.shade_auto_smooth(angle=math.radians(angle))
    ob.select_set(False)


def hose(rig, points, cuff=27):
    """Clear corrugated breathing tube: 35 mm cuff over the spigot, then 6 mm ribs."""
    pts = [Vector(p) * S for p in points]
    cu = bpy.data.curves.new("path", "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co, bp.handle_left_type, bp.handle_right_type = p, "AUTO", "AUTO"
    sp.bezier_points[0].handle_right_type = "FREE"
    sp.bezier_points[0].handle_right = pts[0] + Vector((-0.5, 0, 0))
    dense = []
    for a, b in zip(sp.bezier_points, list(sp.bezier_points)[1:]):
        for i in range(200):
            t = i / 200
            dense.append((1 - t) ** 3 * a.co + 3 * (1 - t) ** 2 * t * a.handle_right + 3 * (1 - t) * t * t * b.handle_left + t ** 3 * b.co)
    verts, faces, n, run, last = [], [], 64, 0.0, dense[0]
    up, rings, step, need = Vector((0, 1, 0)), 0, 0.6 * S, 0.0
    for i, p in enumerate(dense[:-1]):
        run += (p - last).length
        last = p
        if run < need:
            continue
        need = run + step
        t = (dense[i + 1] - p).normalized()
        u = (up - t * up.dot(t)).normalized()
        w, up, mm = t.cross(u), u, run / S
        k = min(1, max(0, (mm - cuff) / 4))
        r = (1 - k) * 19.6 + k * (17.6 + 1.9 * math.cos(2 * math.pi * mm / 6.0))
        for j in range(n):
            a = 2 * math.pi * j / n
            verts.append(p + (u * math.cos(a) + w * math.sin(a)) * r * S)
        if rings:
            q = (rings - 1) * n
            faces += [(q + j, q + (j + 1) % n, q + n + (j + 1) % n, q + n + j) for j in range(n)]
        rings += 1
    me = bpy.data.meshes.new("hose")
    me.from_pydata(verts, [], faces)
    ob = bpy.data.objects.new("hose", me)
    bpy.context.collection.objects.link(ob)
    ob.data.materials.append(MATS["hose"])
    mod = ob.modifiers.new("wall", "SOLIDIFY")
    mod.thickness, mod.offset = 1.2 * S, -1
    for f in me.polygons:
        f.use_smooth = True
    ob.parent = rig
    return ob


def area(name, at, look, size, watts, size_y=None):
    l = bpy.data.lights.new(name, "AREA")
    l.shape, l.size, l.size_y, l.energy = "RECTANGLE", size, size_y or size, watts
    ob = bpy.data.objects.new(name, l)
    ob.location = at
    ob.rotation_euler = (Vector(look) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.collection.objects.link(ob)
    return ob


def move(name, table):
    """First matching prefix wins."""
    for prefixes, d in table:
        if name.startswith(prefixes):
            return Vector(d) * S
    return Vector((0, 0, 0))


CART = ("sensor_cartridge", "cartridge_seal", "oxygen_cell", "cell_plug", "pressure_board", "humidity_board", "warmer_0", "warmer_1")
EXPLODE = [
    (("box_lid",), (0, -250, 0)), (("box_cap",), (0, -290, 0)), (("box_seal",), (0, -205, 0)),
    (("baffle_screw",), (-64, -150, -20)), (("baffle", "fan_frame", "fan_blades"), (-36, -150, -20)), (("fan_screw",), (0, -150, -20)), (("fan_nut",), (-56, -150, -20)),
    (("splash_guard",), (34, -150, -62)), (("guard_screw",), (34, -150, -84)), (("co2_blank", "co2_oring"), (34, -150, 56)),
    (("oxygen_cell", "cell_plug"), (34, -150, 60)), (CART, (34, -150, 0)),
    (("inlet_port",), (-70, 0, 0)), (("port_screw_left",), (-128, 0, 0)), (("port_oring_left_outer",), (-32, 0, 0)),
    (("inlet_ring", "port_oring_left_inner"), (0, 0, 0)),
    (("outlet_trim",), (112, 0, 0)), (("venturi", "tap_stub", "gas_probe"), (76, 0, 0)), (("port_screw_right",), (128, 0, 0)), (("port_oring_right_outer",), (34, 0, 0)),
    (("pod_screw",), (-185, -20, 178)), (("pod_cover", "pod_lettering", "screen_window", "start_button"), (-185, -20, 136)),
    (("screen_panel", "screen_image", "controller_board", "usb_socket"), (-185, -14, 92)), (("screen_frame",), (-185, -10, 66)), (("screen_screw",), (-185, -10, 48)), (("pod_trim",), (0, 0, 116)),
    (("roof_screw",), (0, 0, 92)), (("battery", "converter_board", "warmer_switch", "boost", "flow_sensor"), (0, 0, 74)), (("power",), (0, 34, 40)),
    (("pod_tray",), (0, 0, 40)),
    (("foot_screw",), (0, 0, 0)), (("foot",), (0, 0, -55)),
    (("drain_body", "drain_oring", "drain_stub"), (0, 0, -40)), (("drain_nut",), (0, 0, 0)),
]
SENSORS = [
    (("splash_guard",), (0, 0, -34)), (("guard_screw",), (0, 0, -58)), (("co2_blank", "co2_oring"), (0, 0, 52)),
    (("oxygen_cell", "cell_plug"), (0, 0, 46)),
]
HOSE = [(-130.2, 79.5, 78), (-215, 80, 84), (-300, 84, 150), (-345, 95, 300), (-350, 100, 480)]

# camera position, target (both mm, before the lean), lens, size, then what to leave out, offsets, flags
SHOTS = {
    "hero": dict(cam=(380, -660, 420), at=(30, 62, 88), lens=64, res=(2400, 1600)),
    "front": dict(cam=(34, -900, 130), at=(34, 60, 86), lens=76, res=(2400, 1400)),
    "exploded": dict(cam=(560, -900, 560), at=(34, -60, 146), lens=51, res=(2400, 2000), hide=("tube", "drain_tube", "hose", "box_seal"), offset=EXPLODE, float=True),
    "outlet": dict(cam=(350, -260, 250), at=(160, 72, 108), lens=66, res=(2000, 1500)),
    "inlet": dict(cam=(-330, -300, 215), at=(-128, 60, 84), lens=80, res=(2000, 1500)),
    "sensors": dict(cam=(230, -350, 330), at=(56, 79, 130), lens=75, res=(2000, 1600), only=CART + ("splash_guard", "guard_screw", "co2_blank", "co2_oring"), offset=SENSORS, float=True),
    "electronics": dict(cam=(150, -190, 480), at=(62, 74, 180), lens=80, res=(2000, 1500), hide=("pod_cover", "pod_lettering", "pod_trim", "pod_screw", "start_button", "screen_", "controller_board", "usb_socket")),
    "screen": dict(cam=(10, -330, 420), at=(38, 76, 186), lens=80, res=(2000, 1500)),
    "rear": dict(cam=(330, 640, 300), at=(4, 70, 98), lens=60, res=(2400, 1600)),
    "section": dict(cam=(60, -700, 190), at=(48, 76, 88), lens=72, res=(2400, 1500), folder="section", hide=("hose",)),
}


def shoot(name):
    shot = SHOTS[name]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    build_materials()
    rig = bpy.data.objects.new("rig", None)
    bpy.context.collection.objects.link(rig)
    folder = HERE / "build" / shot.get("folder", "")
    for f in sorted(folder.glob("*.stl")):
        n = f.stem
        if n.startswith(shot.get("hide", "~")) or ("only" in shot and not n.startswith(shot["only"])):
            continue
        bpy.ops.wm.stl_import(filepath=str(f), global_scale=S)
        ob = bpy.context.selected_objects[0]
        ob.select_set(False)
        ob.data.materials.append(MATS[MATERIAL_OF[n]])
        if n == "screen_image":
            lay_flat(ob.data)
        smooth(ob)
        ob.parent = rig
        ob.location = move(n, shot.get("offset", []))
    if "hose" not in shot.get("hide", ()) and "only" not in shot:
        hose(rig, HOSE)
    lean = Matrix.Rotation(-math.atan2(6, 123), 4, "X")
    rig.matrix_world = lean
    bpy.context.view_layer.update()
    feet = [o for o in rig.children if o.name.startswith("foot_pad")]
    low = min(((o.matrix_world @ Vector(c)).z for o in feet for c in o.bound_box), default=0)
    floor = -14 if shot.get("float") else low

    w, d, r = 60, 22, 7                      # seamless paper: floor, curve, wall
    sweep = [(y, 0) for y in (-40, d - r)] + [(d - r + r * math.sin(a), r - r * math.cos(a)) for a in [i * math.pi / 48 for i in range(1, 25)]] + [(d, 40)]
    behind = shot["cam"][1] > 100
    v = [(x, (-y if behind else y), floor + z) for y, z in sweep for x in (-w, w)]
    me = bpy.data.meshes.new("paper")
    me.from_pydata(v, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(sweep) - 1)])
    paper = bpy.data.objects.new("paper", me)
    bpy.context.collection.objects.link(paper)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(MATS["backdrop"])

    f = -1 if behind else 1
    area("key", (-5.5, -5 * f, 8), (0, 0.5, 0.8), 5, 620, 4)
    area("rim", (6.5, 5 * f, 6.5), (0.3, 0.5, 1), 4, 420, 3)
    area("fill", (7, -7 * f, 3.5), (0.3, 0.5, 0.8), 5, 200, 5)
    if not shot.get("float"):
        area("inside", (0, 0.3, 3.8), (0, 0.6, 0.5), 2.5, 60, 1)
    if "only" in shot:                       # a dark part on its own needs more light from the front
        area("front", (2, -6, 5), (0.5, 0.7, 1.4), 4, 450)
    world = bpy.data.worlds.new("w")
    bpy.context.scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = srgb("EEF2F7")
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.55

    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    bpy.context.collection.objects.link(cam)
    cam.location = lean @ (Vector(shot["cam"]) * S)
    at = lean @ (Vector(shot["at"]) * S)
    cam.rotation_euler = (at - cam.location).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = shot["lens"]
    sc = bpy.context.scene
    sc.camera = cam
    sc.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for dev in prefs.devices:
        dev.use = True
    c = sc.cycles
    c.device, c.samples, c.use_denoising, c.denoiser = "GPU", args.samples, True, "OPENIMAGEDENOISE"
    c.max_bounces, c.transmission_bounces, c.transparent_max_bounces = 24, 20, 24
    c.caustics_reflective = c.caustics_refractive = False
    sc.render.resolution_x, sc.render.resolution_y = shot["res"]
    sc.render.resolution_percentage = args.scale
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.view_settings.exposure = 0.25
    args.out.mkdir(parents=True, exist_ok=True)
    sc.render.image_settings.file_format, sc.render.image_settings.quality = "JPEG", 93
    sc.render.filepath = str((args.out / f"{name}.jpg").resolve())
    bpy.ops.render.render(write_still=True)


for s in SHOTS if args.shots == ["all"] else args.shots:
    shoot(s)
