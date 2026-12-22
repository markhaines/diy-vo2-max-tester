"""VO2MAX 3000, design 2: parametric model of the box, every printed part and the bought parts around them.

Usage: uv run --with build123d python cad/vo2max.py

Writes cad/step and cad/stl (printed parts, print side down) and cad/build (the whole assembly, and every component
in place for the renders). Then run cad/check.py.

Millimetres. x runs left to right from the centre, y from the front window (0) to the back (120),
z from the underside (0) to the roof (160). The enclosure is the maker's own model, fetched on the first run and not
kept in this repository. Other bought parts are drawn from their makers' dimensions, simplified.
"""
import json
import math
import pathlib
import urllib.request

from build123d import *

HERE = pathlib.Path(__file__).parent

# --- Ensto Cubo D DPCP162412T, 240 x 160 x 121, stood on its long side with the clear lid as the front window.
# Walls draft by half a degree, so inside sizes are those at the back, where they are tightest.
ENCLOSURE = "https://assets.legrand.com/pim/AUTRE/3D_DPCP162412T_PK2_V1.stp"
BOX_H, BOX_D, LID_D = 160, 120, 45
END_FACE, END_INNER = 120, 116.5      # x of the end walls, outside and inside
ROOF_IN, FLOOR_IN, BACK_IN = 156.45, 3.55, 116.5
ZC = BOX_H / 2

# --- Ports: one 44 mm hole saw does all three holes
HOLE = 44
PORT_Y, PORT_Z = 79.5, 78            # clear of the lid's rim in front and the box's own bosses behind
FLANGE, SCREW = 62, 22.5              # flange size, and screw offset from its centre
ORING_ID, ORING_W, ORING_DEEP = 48, 3.2, 2.3
WALL = END_FACE - END_INNER
INSERT_R, INSERT_DEEP, CLEAR = 2.0, 5.0, 1.7   # M3 heat-set insert hole, M3 clearance radius

# --- Venturi
PIPE, THROAT = 26, 21
STRAIGHT, CONVERGE, THROAT_L, DIFFUSE, FLARE = 27, 13.5, 21, 36, 9
TAP_1 = STRAIGHT - PIPE / 2           # half a bore before the narrowing
TAP_2 = STRAIGHT + CONVERGE + THROAT_L / 2
STUB_OD = 5.0                         # brass tube, sold in 5 mm

# --- Breathing hose: measure the real cuff, then print test rings before the port
SPIGOT_OD, SPIGOT_BORE, SPIGOT_L = 35.0, 29, 28

# --- Sensor cartridge, hung from the roof. The baffle and fan hang from it, so all three lift out together.
CART_X, CART_Y = 55.7, 79.3           # between the box's hollow screw columns, at x = 0 and x = 114
CAV_W, CAV_D, CAV_H = 86, 40, 34
CART_FLOOR = 6.5                      # equals the cell's thread length, so its face sits flush with the gas
CELL_X, BOARD_X, CO2_X = 27.5, -2.0, -31.0
BAFFLE_SCREW_Z = 13
CO2_BORE, CO2_L = 21.5, 23            # takes a 20 mm infrared cell, or an adapter for a thermal one
ROOF_SCREWS = [(sx * 36, sy * 24) for sx in (-1, 1) for sy in (-1, 1)]

# --- Electronics console, on the roof behind the lid joint so the window still comes off
POD_W, POD_D, POD_WALL, POD_FLOOR = 140, 74, 2.4, 3.0
POD_X, POD_Y = 44, 83
FRONT_H, SLOPE, TRIM_H, COVER_H = 19, 18, 2, 5     # tray height at the front, and the slope that faces the rider
SCREEN_FACE = 2.4                     # the screen's glass above the tray's rim; a 2 mm clear window covers it

FONT_FILE = pathlib.Path("~/Library/Fonts/ArchivoExpanded-Bold.ttf").expanduser()   # free from Google Fonts
FONT = dict(font_path=str(FONT_FILE)) if FONT_FILE.exists() else dict(font="Arial", font_style=FontStyle.BOLD)

parts, printed, fasteners = {}, {}, []


def add(name, shape, material, label=None):
    """Register a component, already in its assembled position."""
    solids = shape.solids()
    shape = solids[0] if len(solids) == 1 else Compound(children=[Solid(s.wrapped) for s in solids])
    shape.label = name
    parts[name] = (shape, material)
    return shape


def add_printed(name, shape, material, place=Location(), turn=Location()):
    """`shape` is in its own frame. `place` puts it in the assembly, `turn` puts it print side down."""
    add(name, place * shape, material)
    printed[name] = turn * shape


def cyl(r, h, z=0, x=0, y=0):
    return Pos(x, y, z) * Cylinder(r, h, align=(Align.CENTER, Align.CENTER, Align.MIN))


def block(w, d, h, z=0, x=0, y=0, r=0, chamfer_top=0):
    s = Pos(x, y, z) * extrude(RectangleRounded(w, d, r) if r else Rectangle(w, d), h)
    return chamfer(s.faces().sort_by(Axis.Z)[-1].outer_wire().edges(), chamfer_top) if chamfer_top else s


def cone(r1, r2, h, z=0):
    return cyl(r1, h, z) if abs(r1 - r2) < 1e-6 else Pos(0, 0, z) * Cone(r1, r2, h, align=(Align.CENTER, Align.CENTER, Align.MIN))


def ring_groove(z, w=ORING_W, inner=ORING_ID / 2, deep=ORING_DEEP):
    return cyl(inner + w, deep, z) - cyl(inner, deep, z)


def corners(offset=SCREW):
    return [(sx * offset, sy * offset) for sx in (-1, 1) for sy in (-1, 1)]


def thread(r_major, pitch, length, deep=0.61):
    """A solid male thread. Subtract it for a female one."""
    d, half = deep * pitch, pitch * 0.42
    helix = Helix(pitch, length + pitch, r_major - d)
    prof = Plane(helix @ 0, x_dir=(1, 0, 0), z_dir=(0, 1, 0)) * make_face(
        Polyline((-0.4, -half), (d, -0.07 * pitch), (d, 0.07 * pitch), (-0.4, half), close=True))
    ridge = Pos(0, 0, -pitch / 2 - 0.2) * sweep(prof, path=helix, frame=SweepFrame.FRENET)
    return (cyl(r_major - d, length) + ridge) & cyl(r_major + 1, length)


def button_screw(name, place, length, d=3.0):
    """Black button-head screw; `place` is under the head with +z pointing out of the head."""
    head = cyl(0.95 * d, 0.55 * d)
    head = fillet(head.edges().sort_by(Axis.Z)[-1], 0.45 * d)
    head -= Pos(0, 0, 0.2 * d) * extrude(RegularPolygon(0.36 * d, 6), d)
    add(name, place * (head + cyl(d / 2 - 0.15, length, -length)), "black_steel")
    fasteners.append(f"M{d:g} x {length} button")


# ------------------------------------------------------------------ bought: enclosure
def enclosure():
    step = HERE / "build" / "enclosure.stp"
    if not step.exists():
        step.parent.mkdir(exist_ok=True)
        urllib.request.urlretrieve(ENCLOSURE, step)
    base, lid = sorted(import_step(step).solids(), key=lambda s: s.bounding_box().max.Z)
    stand = Pos(0, LID_D, ZC) * Rot(X=90)
    base, lid = stand * base, stand * lid

    port = Rot(Y=90) * Cylinder(HOLE / 2, 20)
    drill = Rot(Y=90) * Cylinder(CLEAR, 14)
    for s in (-1, 1):
        base -= Pos(s * 118, PORT_Y, PORT_Z) * port
        for a, b in corners():
            base -= Pos(s * 118, PORT_Y + a, PORT_Z + b) * drill
    base -= Pos(CART_X + CELL_X, CART_Y, BOX_H) * Cylinder(HOLE / 2, 20)
    for x, y in ROOF_SCREWS:
        base -= Pos(CART_X + x, CART_Y + y, BOX_H) * Cylinder(CLEAR, 20)
    base -= Pos(DRAIN_X, DRAIN_Y, 2) * Cylinder(6.25, 12)
    add("box_base", base, "shell")
    add("box_lid", lid, "clear")
    seal = Pos(0, LID_D - 2.4, ZC) * (Box(238.4, 1.2, 158.4) - Box(233.6, 1.2, 153.6)) - lid - base
    parts["box_seal"] = (Compound(children=[Solid(s.wrapped) for s in seal.solids() if s.volume > 20]), "rubber")
    for i, (x, z) in enumerate([(sx * 114, sz * 74) for sx in (-1, 1) for sz in (-1, 1)] + [(0, -73.7), (0, 73.7)]):
        cap = Pos(x, 7.9, ZC + z) * Rot(X=90) * chamfer(cyl(3.9, 7).edges().sort_by(Axis.Z)[-1], 1.2)
        add(f"box_cap_{i}", cap, "shell")


# ------------------------------------------------------------------ ports
RIGHT = Plane((END_FACE, PORT_Y, PORT_Z), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location
LEFT = Plane((-END_FACE, PORT_Y, PORT_Z), x_dir=(0, -1, 0), z_dir=(-1, 0, 0)).location
FLANGE_T = 7


def flange():
    f = block(FLANGE, FLANGE, FLANGE_T, r=10)
    f = chamfer(f.faces().sort_by(Axis.Z)[-1].outer_wire().edges(), 1.2)
    f -= ring_groove(0)
    for x, y in corners():
        f -= cyl(CLEAR, FLANGE_T, 0, x, y) + cyl(3.4, 5, FLANGE_T - 2.2, x, y)
    return f


def clamp_ring(bore, bell):
    """Inside the box: carries blind inserts, and a second O-ring so the screw holes cannot leak."""
    r = block(FLANGE, FLANGE, 7.5, -WALL - 7.5, r=10) + cyl(HOLE / 2 - 0.3, WALL - 0.3, -WALL)
    r -= cyl(bore / 2, 20, -15)
    if bell:                                       # 45 degree lead-in: prints clean, and calibration covers the loss
        r -= cone(bore / 2 + bell, bore / 2, bell, -WALL - 7.5)
    r -= ring_groove(-WALL - ORING_DEEP)
    for x, y in corners():
        r -= cyl(INSERT_R, INSERT_DEEP, -WALL - INSERT_DEEP, x, y)
    return r


def ports():
    inlet = flange() + cyl(20.5, 3, FLANGE_T) + cyl(SPIGOT_OD / 2, SPIGOT_L, FLANGE_T + 3)
    inlet = chamfer(inlet.edges().filter_by(GeomType.CIRCLE).sort_by(Axis.Z)[-1], 1)
    inlet -= cyl(SPIGOT_BORE / 2, 60, -1)
    add_printed("inlet_port", inlet, "lime", LEFT)
    add_printed("inlet_ring", clamp_ring(SPIGOT_BORE, 0), "graphite", LEFT)
    add_printed("outlet_ring", clamp_ring(PIPE, 6), "graphite", RIGHT)

    z1 = STRAIGHT + CONVERGE
    z2, z3 = z1 + THROAT_L, z1 + THROAT_L + DIFFUSE
    length = z3 + FLARE
    t, rp, rt = 3, PIPE / 2, THROAT / 2
    outer = (cyl(rp + t, STRAIGHT) + cone(rp + t, rt + t, CONVERGE, STRAIGHT) + cyl(rt + t, THROAT_L, z1)
             + cone(rt + t, rp + t, DIFFUSE, z2) + cone(rp + t, rp + t + 5, FLARE - 4, z3) + cyl(rp + t + 5, 4, length - 4))
    body = flange() + outer
    for z, r in ((TAP_1, rp), (TAP_2, rt)):        # boss for each pressure tap, with a 45 degree underside
        top = rp + t + 4.5
        body += extrude(Plane.YZ * make_face(Polyline((0, z - 5 - top), (top, z - 5), (top, z + 5), (0, z + 5), close=True)), 5, both=True) \
            & (cyl(30, length) - cyl(r + 1, length))
    pz = z3 - 5                                    # temperature probe pocket on the back, after the measuring section
    body += extrude(Plane.XZ * make_face(Polyline((0, pz - 5 - 22), (22, pz - 5), (22, pz + 5), (0, pz + 5), close=True)), 5, both=True) \
        & (cyl(30, length) - cyl(rp, length))
    bore = (cyl(rp, STRAIGHT) + cone(rp, rt, CONVERGE, STRAIGHT) + cyl(rt, THROAT_L, z1)
            + cone(rt, rp, DIFFUSE, z2) + cone(rp, rp + 5.5, FLARE, z3))
    body -= bore
    top = rp + t + 4.5
    for z, r in ((TAP_1, rp), (TAP_2, rt)):
        body -= Pos(0, 0, z) * Rot(X=-90) * (cyl(0.6, 30) + cyl(STUB_OD / 2 + 0.05, 20, top - 6))
    body -= Pos(0, 0, pz) * Rot(Y=90) * cyl(2.6, 30)
    body -= cyl(22, 2.5, length - 2.5) - cyl(rp + t + 3, 2.5, length - 2.5)            # seat for the lime ring
    add_printed("venturi", body, "graphite", RIGHT)

    lime = cyl(rp + t + 5, 9, length - 2.4) - cyl(rp + t + 3.1, 9, length - 2.4)
    for a in range(0, 360, 45):                    # notched, so a hand or a wall cannot seal it
        lime -= Rot(Z=a + 22.5) * Pos(20, 0, length + 4.6) * Box(14, 7, 5)
    add_printed("outlet_trim", lime, "lime", RIGHT)

    for i, z in enumerate((TAP_1, TAP_2), 1):
        stub = cyl(STUB_OD / 2, 20) - cyl(STUB_OD / 2 - 0.45, 20)
        add(f"tap_stub_{i}", RIGHT * Pos(0, 0, z) * Rot(X=-90) * Pos(0, 0, top - 6) * stub, "brass")
    add("gas_probe", RIGHT * Pos(0, 0, pz) * Rot(Y=90) * (cyl(2.4, 8, 10)), "black_plastic")

    for side, loc in (("left", LEFT), ("right", RIGHT)):
        for i, (x, y) in enumerate(corners()):
            button_screw(f"port_screw_{side}_{i}", loc * Pos(x, y, FLANGE_T - 2.2), 12)
        for where, z in (("outer", 0), ("inner", -WALL - ORING_DEEP)):
            add(f"port_oring_{side}_{where}", loc * ring_groove(z, 3.0, ORING_ID / 2 + 0.1), "rubber")


# ------------------------------------------------------------------ sensor cartridge
def cartridge():
    top = CART_FLOOR + CAV_H
    place = Pos(CART_X, CART_Y, ROOF_IN - top)
    flange_w, flange_d, flange_t = 96, 60, 6
    body = block(CAV_W + 6, CAV_D + 6, top, r=7) + block(flange_w, flange_d, flange_t, top - flange_t, r=8)
    neck = loft([Pos(0, 0, top - flange_t - 9) * RectangleRounded(CAV_W + 6, CAV_D + 6, 7),
                 Pos(0, 0, top - flange_t) * RectangleRounded(flange_w, flange_d, 8)])
    body += neck
    body -= block(CAV_W, CAV_D, CAV_H, CART_FLOOR, r=4)
    body += cyl(CO2_BORE / 2 + 3, CO2_L, 0, CO2_X) & block(CAV_W + 2, CAV_D + 2, CO2_L, r=5)
    body -= cyl(CO2_BORE / 2, CO2_L, 0, CO2_X)
    body -= Pos(CELL_X, 0, 0) * thread(8.15, 1.0, CART_FLOOR)
    for y in (-9.7, 9.8):
        body -= cyl(4.5, CART_FLOOR, 0, BOARD_X, y)
        body += (cyl(6.5, 2, CART_FLOOR, BOARD_X, y) - cyl(4.5, 2, CART_FLOOR, BOARD_X, y))
    cord = block(flange_w - 3, flange_d - 3, 1.5, top - 1.5, r=6.5) - block(flange_w - 6.6, flange_d - 6.6, 1.5, top - 1.5, r=4.7)
    body -= cord
    for x, y in ROOF_SCREWS:
        body -= cyl(INSERT_R, INSERT_DEEP, top - INSERT_DEEP, x, y)
    shroud_screws = [(sx * 41, sy * 17.5) for sx in (-1, 1) for sy in (-1, 1)]
    for x, y in shroud_screws:
        body -= cyl(INSERT_R, INSERT_DEEP - 0.5, 0, x, y)
    for y in (-14, 14):                            # the baffle screws on here
        body += block(6, 10, 14, CART_FLOOR - 1, -CAV_W / 2 + 1, y)
        body -= Pos(-CAV_W / 2 - 3, y, BAFFLE_SCREW_Z) * Rot(Y=90) * cyl(INSERT_R, INSERT_DEEP)
    body -= Pos(-CAV_W / 2 - 2, 8, CART_FLOOR + 27) * Rot(Y=90) * Cylinder(2.5, 12)    # fan cable, sealed with silicone
    add_printed("sensor_cartridge", body, "graphite", place)
    add("cartridge_seal", place * (cord), "rubber")

    guard = block(CAV_W + 6, CAV_D + 6, 10, -10, r=7) - block(CAV_W + 1, CAV_D + 1, 8, -8, r=4.5)
    for x, y in shroud_screws:
        guard += cyl(4, 8, -8, x, y) & block(CAV_W + 6, CAV_D + 6, 10, -10, r=7)
        guard -= cyl(CLEAR, 12, -11, x, y) + cyl(3.1, 2.5, -10, x, y)
    for i in range(-5, 6):
        guard -= Pos(i * 6.4, 0, -4) * Box(3, 80, 5)
        guard -= Pos(i * 6.4, 0, -9) * Box(3, 30, 4)
    for y in (-8, 0, 8):
        guard -= Pos(0, y, -4) * Box(120, 3, 5)
    add_printed("splash_guard", guard, "graphite", place, Pos(0, 0, 10))
    for i, (x, y) in enumerate(shroud_screws):
        button_screw(f"guard_screw_{i}", place * Pos(x, y, -7.5) * Rot(X=180), 10)

    plug = cyl(CO2_BORE / 2 - 0.2, CO2_L) + cyl(CO2_BORE / 2 + 1, 2.5, CO2_L)
    plug -= cyl(CO2_BORE / 2, 2.4, 8) - cyl(9.05, 2.4, 8)
    plug -= cyl(8, CO2_L - 3, 0)
    plug += block(16, 3, 6, CO2_L + 2.4) & block(16, 3, 6, CO2_L + 2.4, chamfer_top=1)
    add_printed("co2_blank", plug, "lime", place * Pos(CO2_X, 0, 0), Pos(0, 0, 0))
    add("co2_oring", place * Pos(CO2_X, 0, 8.2) * (cyl(10.7, 2) - cyl(9.1, 2)), "rubber")

    # AO2 cell, AA428-210: 29.3 diameter, 31.75 over the shoulder, M16 x 1 nose
    cell = cyl(14.65, 24.7) + cyl(10, 7.05, 24.7) + Pos(0, 0, -6.5) * cyl(7.3, 6.5)
    cell = chamfer(cell.edges().filter_by(GeomType.CIRCLE).filter_by(lambda e: abs(e.radius - 14.65) < 0.01), 0.8)
    cell -= Pos(0, 0, 28.5) * Box(9.3, 9.3, 6.6)
    add("oxygen_cell", place * Pos(CELL_X, 0, CART_FLOOR + 0.05) * cell, "white_plastic")
    add("cell_plug", place * Pos(CELL_X, 0, CART_FLOOR + 26) * Box(7.6, 5.6, 12, align=(Align.CENTER, Align.CENTER, Align.MIN)), "black_plastic")

    for name, y, w, d, mat in (("pressure_board", -9.7, 27, 20, "pcb_blue"), ("humidity_board", 9.8, 25.4, 17.6, "pcb_black")):
        z = CART_FLOOR + 3
        pcb = block(w, d, 1.6, z, BOARD_X, y, r=1.5)
        for sx in (-1, 1):
            pcb -= cyl(1.1, 2, z, BOARD_X + sx * (w / 2 - 2.5), y + d / 2 - 2.5)
        pcb += block(2.5, 2.5, 0.9, z - 0.9, BOARD_X, y)
        add(name, place * pcb, mat)
        add(name + "_foam", place * Pos(BOARD_X, y, CART_FLOOR + 2.02) * (cyl(6.4, 0.96) - cyl(4.4, 0.96)), "rubber")
    for i, y in enumerate((-17.6, 17.6)):          # two 47 ohm resistors in parallel, about 1 W
        add(f"warmer_{i}", place * Pos(CELL_X - 9, y, CART_FLOOR + 1.8) * Rot(Y=90) * fillet(Cylinder(1.6, 9).edges(), 0.8), "resistor")


# ------------------------------------------------------------------ baffle and fan
BAFFLE_X = CART_X - CAV_W / 2 - 3          # its right face, flat on the cartridge wall
FAN_Y = 72


def baffle():
    y0, y1, z0, z1 = 21, BACK_IN - 1, 13.5, ROOF_IN - 15.5
    # drawn flat: local x = assembly y, local y = assembly z, thickness towards +z (assembly +x)
    p = block(y1 - y0, z1 - z0, 3, r=4)
    cx, cz = (y0 + y1) / 2, (z0 + z1) / 2
    p -= cyl(19.2, 3, 0, FAN_Y - cx, PORT_Z - cz)
    for a, b in corners(16):
        p -= cyl(CLEAR, 3, 0, FAN_Y - cx + a, PORT_Z - cz + b)
    screws = [(CART_Y + y, ROOF_IN - CART_FLOOR - CAV_H + BAFFLE_SCREW_Z) for y in (-14, 14)]
    for y, z in screws:
        p -= cyl(CLEAR, 3, 0, y - cx, z - cz)
    loc = Plane((BAFFLE_X - 3, cx, cz), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location
    add_printed("baffle", p, "frosted", loc)
    for i, (y, z) in enumerate(screws):
        button_screw(f"baffle_screw_{i}", Pos(BAFFLE_X - 3, y, z) * Rot(Y=-90), 8)

    f = block(40, 40, 10, r=3) - cyl(18.9, 10)
    for a, b in corners(16):
        f -= cyl(2.15, 10, 0, a, b)
    f += cyl(10, 9.4, 0.3)
    for a in (45, 135, 225, 315):
        f += Rot(Z=a) * Pos(14, 0, 0.9) * Box(12, 1.6, 1.2)
    blades = cyl(10.05, 6.4, 2.6) - cyl(10.02, 6.4, 2.6)
    blades = [Rot(Z=i * 360 / 7) * Pos(14, 0, 5.8) * Rot(X=38) * Box(8, 8.6, 0.9) for i in range(7)]
    loc = Plane((BAFFLE_X + 0.05, FAN_Y, PORT_Z), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location
    add("fan_frame", loc * f, "fan_frame")
    add("fan_blades", loc * Compound(children=blades), "fan_blade")
    for i, (a, b) in enumerate(corners(16)):
        button_screw(f"fan_screw_{i}", loc * Pos(a, b, 10), 16)
        nut = extrude(RegularPolygon(3.1, 6), 2.4) - cyl(1.5, 2.4)
        add(f"fan_nut_{i}", loc * Pos(a, b, -3.1 - 2.45) * nut, "black_steel")


# ------------------------------------------------------------------ electronics console
SDP_Z = BOX_H + 13.6
SDP_Y = POD_Y


def pod():
    """Sloped console, all of it outside the gas. `on` places a part on the slope: +z out of the cover, z = 0 on the tray's rim."""
    place = Pos(POD_X, POD_Y, BOX_H)
    dx0, dy0 = CART_X - POD_X, CART_Y - POD_Y
    r, tilt = 8, math.radians(SLOPE)
    deep = POD_D / math.cos(tilt)                       # the footprint, measured up the slope
    iw, id_ = POD_W - 2 * POD_WALL, POD_D - 2 * POD_WALL
    on = lambda u, v, z=0: Pos(0, 0, FRONT_H + POD_D / 2 * math.tan(tilt)) * Rot(X=SLOPE) * Pos(u, v, z)
    below = on(0, 0, -100) * Box(400, 400, 200)
    pod_screws = [(sx * (POD_W / 2 - 6), sy * 31) for sx in (-1, 1) for sy in (-1, 1)]
    top = TRIM_H + COVER_H                              # cover's face, above the rim
    skin = 2.6

    outer = block(POD_W, POD_D, 90, r=r) & below
    outer = chamfer(outer.faces().sort_by(Axis.Z)[0].outer_wire().edges(), 1)
    tray = outer - block(iw, id_, 90, POD_FLOOR, r=r - POD_WALL)
    for x, y in pod_screws:
        tray += cyl(5, 90, 0, x, y + 0.9) & outer
        tray -= on(x, y / math.cos(tilt), -7) * cyl(INSERT_R, 8)
    tray -= cyl(HOLE / 2, 20, -1, CELL_X + dx0, dy0)
    for x, y in ROOF_SCREWS:
        tray -= cyl(CLEAR, 20, -1, x + dx0, y + dy0)
    lz = SDP_Z - BOX_H
    for dy in (-6.3, 6.3):
        tray -= Pos(POD_W / 2, SDP_Y - POD_Y + dy, lz) * Rot(Y=90) * Cylinder(4.2, 12)
    tray -= Pos(POD_W / 2, 21, 9) * Rot(Y=90) * Cylinder(2.2, 12)                      # gas probe cable
    usb_z = SCREEN_FACE - 5.7 - 1.6                     # USB-C is on the back of the board
    tray -= on(-POD_W / 2, 0, usb_z) * Rot(Y=90) * extrude(RectangleRounded(7, 12.6, 3), 6, both=True)
    switch = (50, 24)
    tray -= Pos(switch[0], POD_D / 2, switch[1]) * Box(13.2, 12, 8.7)
    for i in range(6):
        tray -= Pos(14 + i * 5, POD_D / 2, 27) * Rot(X=90) * extrude(RectangleRounded(2.4, 16, 1.19), 6, both=True)
    nau, fet, boost = (-44, -14), (-6, -15), (26, 26.5)
    posts = [(nau[0] + sx * 10.16, nau[1] + sy * 8.89) for sx in (-1, 1) for sy in (-1, 1)]
    posts += [(fet[0] + sx * 10, fet[1] + sy * 6) for sx, sy in ((-1, -1), (1, 1))]
    for x, y in posts:
        tray += cyl(2.6, 4, POD_FLOOR - 0.1, x, y)
        tray -= cyl(0.85, 4, POD_FLOOR + 0.5, x, y)
    bat = (-26, 15.6)                                   # pouch cell on foam tape, over the two left roof screws
    for x in (-52, -14, 3):
        tray += block(3, 34, 2.5, POD_FLOOR - 0.1, x, bat[1])
    sx = POD_W / 2 - POD_WALL - 0.3 - 10.25 / 2         # cradle for the pressure sensor
    for s in (-1, 1):
        tray += block(7, 2.2, 10, POD_FLOOR - 0.1, sx, s * 16)
    add_printed("pod_tray", tray, "graphite", place)

    ring = lambda h: extrude(RectangleRounded(iw, deep - 2 * POD_WALL, r - POD_WALL), h)
    trim = block(POD_W + 1.2, deep + 1.2, TRIM_H, r=r + 0.6) - ring(TRIM_H)
    for x, y in pod_screws:
        v = y / math.cos(tilt)
        trim += cyl(4.8, TRIM_H, 0, x, v) & block(POD_W, deep, TRIM_H, r=r)
        trim -= cyl(CLEAR, TRIM_H, 0, x, v)
    add_printed("pod_trim", trim, "lime", place * on(0, 0))

    # cover, drawn with z = 0 on its joint with the trim
    cover = block(POD_W, deep, COVER_H, r=r)
    cover = chamfer(cover.faces().sort_by(Axis.Z)[-1].outer_wire().edges(), 1.6)
    cover -= ring(COVER_H - skin)
    for x, y in pod_screws:
        v = y / math.cos(tilt)
        cover += cyl(4.8, COVER_H - 1, 0, x, v) & block(POD_W, deep, COVER_H, r=r)
        cover -= cyl(CLEAR, COVER_H, 0, x, v) + cyl(3.4, 5, COVER_H - 2.0, x, v)
    pcb_u = -POD_W / 2 + POD_WALL + 1.7 + 24.5          # USB socket's mouth just inside the wall
    view_u = pcb_u + 2.0
    cover -= Pos(view_u, 0, 0) * block(42, 31.8, COVER_H, r=1.5)
    cover -= Pos(view_u, 0, COVER_H - 1.4) * loft([RectangleRounded(42, 31.8, 1.5), Pos(0, 0, 1.4) * RectangleRounded(44.8, 34.6, 2.9)])
    under = COVER_H - skin
    back = SCREEN_FACE - 8.2 - TRIM_H                   # ends of the board's own brass pillars
    stand = [(pcb_u + a * 21.5, b * 22.6) for a in (-1, 1) for b in (-1, 1)]
    for u, v in stand:
        cover += cyl(2.7, under - back + 0.1, back, u, v)
        cover -= cyl(0.85, 8, back, u, v)
    button = (54, -23)
    cover -= cyl(6.1, COVER_H, 0, *button)
    text = Compound(children=[
        Pos(-11, 16, 0) * Text("VO2MAX", font_size=13, **FONT, align=(Align.MIN, Align.CENTER)),
        Pos(-11, -1, 0) * Text("3000", font_size=13, **FONT, align=(Align.MIN, Align.CENTER))])
    inlay = Pos(0, 0, COVER_H - 0.8) * extrude(text, 0.8)
    cover -= inlay
    flip, lid = Rot(X=180), place * on(0, 0, TRIM_H)
    add_printed("pod_cover", cover, "graphite", lid, flip)
    add_printed("pod_lettering", inlay, "lime", lid, flip)
    add("screen_window", lid * Pos(pcb_u, 0, under - 1.9) * block(50, 38.5, 1.88, r=1), "clear")

    frame = block(50, 51, 3, back - 3, pcb_u, 0, r=3) - block(36.5, 35.6, 3, back - 3, pcb_u, 0, r=2)
    frame -= Pos(pcb_u - 24, 0, back) * Box(12, 13, 2.4)                               # room for the USB socket
    pillars = [(pcb_u + a * 21.5, b * 14.5) for a in (-1, 1) for b in (-1, 1)]
    for u, v in stand + pillars:
        frame -= cyl(1.15, 4, back - 3.5, u, v)
    add_printed("screen_frame", frame, "graphite", lid)
    for i, (u, v) in enumerate(stand + pillars):
        button_screw(f"screen_screw_{i}", lid * Pos(u, v, back - 3) * Rot(X=180), 8 if i < 4 else 5, 2)

    for i, (x, y) in enumerate(pod_screws):
        button_screw(f"pod_screw_{i}", place * on(x, y / math.cos(tilt), top - 2.0), 10)
    for i, (x, y) in enumerate(ROOF_SCREWS):
        button_screw(f"roof_screw_{i}", place * Pos(x + dx0, y + dy0, POD_FLOOR), 10)

    # Waveshare ESP32-S3-LCD-2: 49 x 35, 8.2 thick over its pillars, from the maker's drawing
    b = place * on(pcb_u, 0, SCREEN_FACE)
    add("screen_panel", b * (block(47.8, 34.6, 2.1, -2.1, 0.6) + block(44, 31, 2.1, -4.15)), "black_plastic")
    add("screen_image", b * Pos(2.0, 0, 0.02) * block(40.8, 30.6, 0.05), "screen")
    pcb = block(49, 35, 1.55, -5.7, r=2)
    for u, v in pillars:
        pcb += cyl(2.1, 2.52, -8.2, u - pcb_u, v) - cyl(0.8, 2.5, -8.2, u - pcb_u, v)
        pcb -= cyl(0.8, 3, -8.2, u - pcb_u, v)
    add("controller_board", b * (pcb + block(7, 7, 0.9, -6.6, 12, -6) + block(6, 5, 1.5, -7.2, 10, 4) + block(5, 7.5, 3, -8.7, -4, 7)), "pcb_blue")
    usb = extrude(RectangleRounded(3.2, 8.9, 1.55), 7.4) - Pos(0, 0, -0.1) * extrude(RectangleRounded(2.5, 8.2, 1.2), 6)
    add("usb_socket", b * Pos(-24.5 - 1.4, 0, -5.72 - 1.6) * Rot(Y=90) * usb, "steel")

    z = POD_FLOOR + 3.95
    cell = fillet(block(65, 35.4, 10, POD_FLOOR + 2.5, *bat).edges().filter_by(Axis.X), 3)
    add("battery", place * cell, "battery")
    add("converter_board", place * (block(25.4, 22.86, 1.6, z, *nau, r=2) + block(9, 4, 1.6, z + 1.5, *nau) + block(3, 6, 3, z + 1.5, nau[0] - 11, nau[1]) + block(3, 6, 3, z + 1.5, nau[0] + 11, nau[1])), "pcb_black")
    add("warmer_switch", place * (block(25.4, 17.7, 1.6, z, *fet, r=1) + block(9, 7, 3, z + 1.5, fet[0] - 5, fet[1] - 3) + block(6, 6, 1.6, z + 1.5, fet[0] + 6, fet[1])), "pcb_green")
    add("boost_board", place * (block(22, 12, 1.6, POD_FLOOR + 1, *boost, r=0.5) + block(6, 6, 3, POD_FLOOR + 2.5, boost[0] - 3, boost[1]) + block(4, 4, 1.2, POD_FLOOR + 2.5, boost[0] + 5, boost[1])), "pcb_blue")
    add("boost_foam", place * block(20, 10, 0.96, POD_FLOOR + 0.02, *boost), "rubber")

    p = lid * Pos(*button, COVER_H)
    add("start_button_body", p * (cyl(7.2, 1.6, 0.02) - cyl(5, 1.6, 0.02) + cyl(5.9, 15, -15) + cyl(7.2, 1.8, -skin - 1.85)), "black_plastic")
    add("start_button", p * chamfer(cyl(4.7, 2.4, 0.05).edges().sort_by(Axis.Z)[-1], 0.5), "lime")
    s = place * Pos(switch[0], POD_D / 2, switch[1]) * Rot(X=-90)
    rocker = extrude(RectangleRounded(15, 10.5, 1), 1.6) - Pos(0, 0, 0.4) * extrude(Rectangle(11, 7), 2) + block(12.8, 8.3, 14, -13.95)
    add("power_switch", s * Pos(0, 0, 0.02) * rocker, "black_plastic")
    add("power_rocker", s * Pos(0, 0, 0.5) * Rot(Y=7) * block(10, 6.4, 1.9, 0.75), "black_plastic")

    # SDP810, ports towards the outlet
    s = Pos(sx, SDP_Y - POD_Y, lz) * Box(10.25, 29, 18)
    s = chamfer(s.edges().filter_by(Axis.X), 1)
    for dy in (-6.3, 6.3):
        s += Pos(sx + 10.25 / 2, dy, lz) * Rot(Y=90) * (cyl(2, 13.5) + cyl(4, 1.2, 2.6) + cone(2.6, 1.75, 6, 7.5))
    for i in range(4):
        s += Pos(sx - 10.25 / 2 - 2, -3 + 2 * i, lz) * Box(4.2, 0.5, 0.5)
    add("flow_sensor", place * s, "black_plastic")


def tubes():
    """Clear 4 mm bore tube from the pressure sensor down to each tap: always falling, so water drains away."""
    x0 = POD_X + POD_W / 2 - POD_WALL - 0.3 + 7.5
    for i, (dy, tap) in enumerate(((-6.3, TAP_1), (6.3, TAP_2)), 1):
        end = Vector(END_FACE + tap, PORT_Y, PORT_Z + PIPE / 2 + 3 + 4.5 + 1)
        start = Vector(x0, SDP_Y + dy, SDP_Z)
        out = 143 if i == 1 else 168
        path = Spline(start, Vector(out, (start.Y + end.Y) / 2, SDP_Z - 24), end + Vector(0, 0, 12), end,
                      tangents=[(1, 0, 0), (0, 0, -1)])
        sec = Plane(path @ 0, z_dir=path % 0) * (Circle(3) - Circle(2.62))
        add(f"tube_{i}", sweep(sec, path=path), "silicone")


# ------------------------------------------------------------------ feet and drain
DRAIN_X, DRAIN_Y = -62, 101
FOOT_X, FOOT_REAR, FOOT_FRONT = 103, 22, 28


def feet():
    for s, side in ((-1, "left"), (1, "right")):
        w = 26
        prof = make_face(Polyline((8, 0), (127, 0), (127, -18), (123, -FOOT_REAR), (98, -FOOT_REAR - 1.2), (86, -9), (46, -9),
                                  (34, -FOOT_REAR - 4.3), (8, -FOOT_FRONT + 0.4), (4, -FOOT_FRONT + 5), (4, -4), close=True))
        foot = Pos(-w / 2, 0, 0) * extrude(Plane.YZ * prof, w)
        hole = s * (114 - FOOT_X)
        foot += Pos(s * 2, 124.05, 6) * Box(30, 5.9, 36)                              # tab behind the box
        foot -= Pos(hole, 124, 15) * Rot(X=90) * Cylinder(2.8, 8)                       # M4 heat-set insert
        turn = Rot(Y=-90 * s)
        add_printed(f"foot_{side}", foot, "graphite", Pos(s * FOOT_X, 0, 0), turn)
        button_screw(f"foot_screw_{side}", Pos(s * 114, 117.5, 15) * Rot(X=90), 8, 4)
        for j, (y, z) in enumerate(((20, -FOOT_REAR - 5.5), (111, -FOOT_REAR - 1.1))):
            pad = Pos(s * FOOT_X, y, z) * Rot(X=-math.degrees(math.atan2(FOOT_FRONT - FOOT_REAR, 123))) * Pos(0, 0, -3.2) * cyl(6.35, 3)
            add(f"foot_pad_{side}_{j}", pad, "rubber")


def drain():
    body = block(24, 24, 12, -12, r=5)
    body = chamfer(body.faces().sort_by(Axis.Z)[0].outer_wire().edges(), 1.2)
    body += thread(5.9, 1.5, 8)
    body -= cyl(2.5, 16, -6)
    body -= Pos(0, 0, -6) * Rot(X=-90) * (cyl(2.0, 14) + cyl(STUB_OD / 2 + 0.05, 9, 4))
    body -= ring_groove(-1.1, 1.9, 8, 1.1)
    place = Pos(DRAIN_X, DRAIN_Y, 0)
    add_printed("drain_body", body, "graphite", place, Pos(0, 0, 12))
    add("drain_oring", place * ring_groove(-1.1, 1.5, 8.1, 1.1), "rubber")
    nut = extrude(RegularPolygon(11, 6), 4)
    nut -= thread(6.2, 1.5, 4)
    for a in (0, 60, 120):                         # water reaches the drain under the nut
        nut -= Rot(Z=a + 30) * Box(40, 3, 3)
    add_printed("drain_nut", nut, "lime", place * Pos(0, 0, FLOOR_IN), Rot(X=180))
    add("drain_stub", place * Pos(0, 4, -6) * Rot(X=-90) * (cyl(STUB_OD / 2, 20) - cyl(STUB_OD / 2 - 0.45, 20)), "brass")
    path = Spline(Vector(DRAIN_X, DRAIN_Y + 14, -6), Vector(DRAIN_X, DRAIN_Y + 34, -7), Vector(DRAIN_X + 14, DRAIN_Y + 62, -21.5), Vector(DRAIN_X + 50, DRAIN_Y + 84, -25.5),
                  tangents=[(0, 1, 0), (1, 0.2, 0)])
    add("drain_tube", sweep(Plane(path @ 0, z_dir=path % 0) * (Circle(3) - Circle(2.62)), path=path), "silicone")


def main():
    for f in (enclosure, ports, cartridge, baffle, pod, tubes, feet, drain):
        f()
    for d in ("step", "stl", "build", "build/section"):
        (HERE / d).mkdir(exist_ok=True)
        for old in (HERE / d).glob("*.st*"):
            old.unlink()
    for name, shape in printed.items():
        shape = Pos(0, 0, -shape.bounding_box().min.Z) * shape
        export_stl(shape, HERE / "stl" / f"{name}.stl", tolerance=0.02, angular_tolerance=0.15)
        export_step(shape, HERE / "step" / f"{name}.step")
    for name, (shape, _) in parts.items():
        export_stl(shape, HERE / "build" / f"{name}.stl", tolerance=0.01, angular_tolerance=0.08)
    # cut through the ports, for one render
    front = Pos(0, PORT_Y - 200, 0) * Box(900, 400, 900)
    for name, (shape, _) in parts.items():
        if shape.bounding_box().max.Y > PORT_Y:
            cut = shape - front if shape.bounding_box().min.Y < PORT_Y else shape
            export_stl(Compound(children=list(cut.solids())), HERE / "build" / "section" / f"{name}.stl", tolerance=0.02, angular_tolerance=0.1)
    export_step(Compound(label="VO2MAX 3000", children=[s for s, _ in parts.values()]), HERE / "build" / "assembly.step")
    (HERE / "build" / "materials.json").write_text(json.dumps({n: m for n, (_, m) in parts.items()}, indent=1))

    print("printed part            size mm               cm3  solids")
    total = 0
    for name, shape in printed.items():
        b, n = shape.bounding_box().size, len(shape.solids())
        total += shape.volume / 1000
        print(f"{name:22}{b.X:7.1f}{b.Y:7.1f}{b.Z:7.1f}{shape.volume / 1000:9.1f}{n:6}")
    print(f"solid plastic {total:.0f} cm3, {total * 1.27:.0f} g of PETG")
    for f in sorted(set(fasteners)):
        print(f"{fasteners.count(f):3} x {f}")


if __name__ == "__main__":
    main()
