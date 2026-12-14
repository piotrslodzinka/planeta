# PLANETA – statek gracza: myśliwiec „Strzała” v2 (Blender 4.2 – 5.x)
#
# v2 (2026-12-14, uwaga użytkownika do v1: „spróbuj jeszcze raz”, z rysunkiem technicznym korwety Bogusława Polcha
#    jako klimatem): nadal własny projekt, ale smuklejszy i bardziej „retro”: długi kadłub z igłowym dziobem,
#    kabina z garbem za nią, wysoki statecznik odchylony do tyłu, jeden duży silnik z okrągłą dyszą na końcu,
#    ciemne wloty z kratkami po bokach kadłuba, cienkie, płaskie skrzydło (podwójna delta) z prowadnicami na końcach,
#    czerwone pierścienie na dziobie, panele, światełka; własne oznaczenia (P-1, znak planety z pierścieniem).
#    Podglądy z góry, z boku, z przodu, z tyłu i 3/4.
# v1: skrzydło-grot, grzbiet, dwa bloki silników, stateczniki na końcach skrzydeł.
# Uruchom: Scripting → Open (ten plik) → Run Script. Albo w tle:
#    blender -b -P planeta_mysliwiec_v2.py -- [--render] [--fast]
# Wynik: GODOT_DIR\mysliwiec.glb (model do gry) i, z --render (lub RENDER = True), podglądy w OUT_DIR.
# Osie: Blender +Y = dziób (w Godocie −Z, przód jak dotąd), +Z = góra. Wymiary w metrach gry.

import bpy, bmesh, math, os, sys
from mathutils import Vector

# ---------------- parametry ----------------
LENGTH = 0.96            # długość od dzioba do dyszy (m); v1: 0,92, dawny trójkąt: 0,70
MARK = "P-1"             # numer na lewym skrzydle
HULL = (0.50, 0.58, 0.74)       # niebieskoszary kadłub (jak na rysunku)
HULL2 = (0.40, 0.47, 0.62)      # ciemniejsze płyty
DARK = (0.06, 0.06, 0.075)      # silnik, wloty
INTAKE = (0.30, 0.10, 0.20)     # kratki wlotów (ciemny fiolet)
RED = (0.75, 0.06, 0.07)        # pierścienie, oznaczenia
GLOW = (1.0, 0.32, 0.12)        # dysza
LIGHTS = [(0.55, 0.20, 0.75), (0.9, 0.75, 0.15), (0.85, 0.12, 0.25)]   # światełka paneli
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render", "mysliwiec")
GODOT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "godot", "assets", "mysliwiec")
RENDER = False
SAMPLES = 64

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if "--render" in args:
    RENDER = True
if "--fast" in args:
    SAMPLES = 16

S = LENGTH / 0.96        # wszystkie liczby niżej są dla długości 0,96 m

# ---------------- scena ----------------
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.curves, bpy.data.cameras, bpy.data.lights):
    for b in list(coll):
        coll.remove(b)
root = bpy.data.objects.new("MYSLIWIEC", None)
bpy.context.scene.collection.objects.link(root)


def mat(name, col, metal=0.35, rough=0.45, emit=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*col, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


M_HULL = mat("kadlub", HULL)
M_HULL2 = mat("plyty", HULL2)
M_DARK = mat("silnik", DARK, 0.5, 0.55)
M_RED = mat("czerwien", RED, 0.2, 0.5)
M_LINE = mat("linie", (0.10, 0.11, 0.14), 0.2, 0.7)
M_GLASS = mat("szyba", (0.02, 0.04, 0.07), 0.0, 0.08)
M_GLOW = mat("dysza", GLOW, 0.0, 0.5, 6.0)
M_LIGHTS = [mat("lampka%d" % i, c, 0.0, 0.4, 1.5) for i, c in enumerate(LIGHTS)]


def link(obj, m):
    obj.data.materials.append(m)
    obj.parent = root
    bpy.context.scene.collection.objects.link(obj)
    return obj


def prism(name, pts, z0, z1, m, mirror=False, top_inset=0.0):
    """Bryła z wielokąta (x, y) wyciągnięta od z0 do z1; top_inset > 0 = ścięte krawędzie u góry."""
    pts = [(x * S, y * S) for x, y in pts]
    if mirror:   # podana prawa połowa: od punktu na osi (x = 0) do drugiego punktu na osi
        pts = pts + [(-x, y) for x, y in reversed(pts[1:-1])]
    bm = bmesh.new()
    lo = [bm.verts.new((x, y, z0 * S)) for x, y in pts]
    face = bm.faces.new(lo)
    bm.normal_update()
    if face.normal.z > 0:
        face.normal_flip()
    ext = bmesh.ops.extrude_face_region(bm, geom=[face])
    top = [v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)]
    for v in top:
        v.co.z = z1 * S
    if top_inset:
        tf = [f for f in ext["geom"] if isinstance(f, bmesh.types.BMFace)][0]
        bmesh.ops.inset_region(bm, faces=[tf], thickness=top_inset * S, depth=0)
        for v in top:
            v.co.z = (z1 - top_inset * 0.7) * S
        for v in tf.verts:
            v.co.z = z1 * S
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return link(bpy.data.objects.new(name, me), m)


def box(name, x0, x1, y0, y1, z0, z1, m):
    return prism(name, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1, m)


def both(fn):
    for sx in (1, -1):
        fn(sx)


def cyl(name, x, y, z, r, depth, m, axis="Z", verts=20):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r * S, depth=depth * S, location=(x * S, y * S, z * S))
    o = bpy.context.active_object
    if axis == "Y":
        o.rotation_euler = (math.pi / 2, 0, 0)
    o.name = name
    o.data.materials.append(m)
    o.parent = root
    return o



M_INTAKE = mat("wlot", INTAKE, 0.2, 0.6)


def loft(name, stations, m, n=8):
    """Kadłub z przekrojów: (y, półszerokość, dół z, góra z); przekrój ośmiokątny ze ściętymi narożnikami."""
    bm = bmesh.new()
    rings = []
    for y, hw, zb, zt in stations:
        zm = (zb + zt) / 2
        h = (zt - zb) / 2
        prof = [(0, zt), (hw * 0.6, zt), (hw, zm + h * 0.35), (hw, zm - h * 0.4), (hw * 0.55, zb),
                (-hw * 0.55, zb), (-hw, zm - h * 0.4), (-hw, zm + h * 0.35), (-hw * 0.6, zt)]
        rings.append([bm.verts.new((x * S, y * S, z * S)) for x, z in prof])
    k = len(rings[0])
    for a, b in zip(rings, rings[1:]):
        for i in range(k):
            bm.faces.new((a[i], a[(i + 1) % k], b[(i + 1) % k], b[i]))
    bm.faces.new(rings[0])
    bm.faces.new(list(reversed(rings[-1])))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return link(bpy.data.objects.new(name, me), m)


def side_plate(name, prof, x, t, m):
    """Pionowa płyta (statecznik) z profilu (y, z) w płaszczyźnie x, grubość t."""
    bm = bmesh.new()
    vs = [bm.verts.new(((x - t / 2) * S, y * S, z * S)) for y, z in prof]
    f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)]:
        v.co.x += t * S
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return link(bpy.data.objects.new(name, me), m)


# ---------------- bryły ----------------
# kadłub: igłowy dziób, gruby w środku (garb za kabiną), na końcu obudowa silnika
loft("kadlub", [(0.50, 0.002, 0.018, 0.022), (0.42, 0.012, 0.008, 0.032), (0.28, 0.028, -0.002, 0.048),
                (0.14, 0.042, -0.01, 0.064), (0.02, 0.05, -0.015, 0.08), (-0.14, 0.055, -0.02, 0.085),
                (-0.30, 0.06, -0.022, 0.082), (-0.38, 0.062, -0.022, 0.078)], M_HULL)
# obudowa silnika (ciemna) i dysza
loft("silnik", [(-0.30, 0.064, -0.026, 0.074), (-0.40, 0.066, -0.028, 0.076), (-0.43, 0.058, -0.02, 0.068)], M_DARK)
cyl("dysza", 0, -0.445, 0.024, 0.045, 0.03, M_DARK, "Y", 24)
cyl("dysza_ogien", 0, -0.458, 0.024, 0.034, 0.006, M_GLOW, "Y", 24)
# kabina: ciemna szyba
loft("kabina", [(0.22, 0.004, 0.04, 0.046), (0.17, 0.024, 0.04, 0.072), (0.08, 0.03, 0.05, 0.085),
                (0.03, 0.02, 0.06, 0.088)], M_GLASS)
# pierścienie na dziobie
for i, y in enumerate((0.30, 0.325)):
    loft("pierscien_%d" % i, [(y + 0.009, 0.03, -0.006, 0.05), (y - 0.009, 0.031, -0.007, 0.051)], M_RED if i == 0 else M_DARK)
# skrzydło: cienka, płaska podwójna delta z ostrymi końcówkami
WING = [(0.0, 0.10), (0.05, 0.06), (0.10, -0.04), (0.39, -0.25), (0.39, -0.29), (0.22, -0.29),
        (0.16, -0.25), (0.06, -0.30), (0.0, -0.30)]
prism("skrzydlo", WING, 0.0, 0.022, M_HULL, mirror=True, top_inset=0.008)
both(lambda sx: prism("plyta_%d" % sx, [(sx * x, y) for x, y in [(0.12, -0.08), (0.30, -0.21), (0.30, -0.26), (0.12, -0.26)]],
                      0.022, 0.025, M_HULL2))


# wloty powietrza po bokach kadłuba (ciemne, z fioletowymi kratkami) i prowadnice na końcach skrzydeł
def intake(sx):
    prism("wlot_%d" % sx, [(sx * x, y) for x, y in [(0.045, 0.06), (0.085, 0.0), (0.085, -0.24), (0.045, -0.26)]],
          -0.02, 0.05, M_DARK, top_inset=0.01)
    box("wlot_kratka_%d" % sx, *sorted((sx * 0.05, sx * 0.08)), -0.02, 0.0, 0.045, 0.052, M_INTAKE)
    for k in range(6):
        y = -0.06 - k * 0.025
        box("wlot_zebro_%d_%d" % (sx, k), *sorted((sx * 0.055, sx * 0.078)), y, y + 0.01, 0.05, 0.055, M_LINE)
    cyl("prowadnica_%d" % sx, sx * 0.395, -0.21, 0.011, 0.008, 0.20, M_HULL2, "Y", 10)
    cyl("prowadnica_cz_%d" % sx, sx * 0.395, -0.10, 0.011, 0.009, 0.025, M_RED, "Y", 10)
    for k, m in enumerate(M_LIGHTS):
        box("lampka_%d_%d" % (sx, k), *sorted((sx * 0.125, sx * 0.14)), -0.10 - k * 0.02, -0.088 - k * 0.02, 0.022, 0.028, m)
    for k in range(5):
        y = -0.16 - k * 0.014
        box("kratka_%d_%d" % (sx, k), *sorted((sx * 0.16, sx * 0.21)), y, y + 0.006, 0.025, 0.029, M_LINE)
    box("linia_%d" % sx, *sorted((sx * 0.10, sx * 0.34)), -0.27, -0.265, 0.016, 0.026, M_LINE)


both(intake)
# wysoki statecznik odchylony do tyłu, z czerwonym pasem i ciemną krawędzią
FIN = [(-0.06, 0.07), (-0.36, 0.07), (-0.44, 0.24), (-0.38, 0.24)]
side_plate("statecznik", FIN, 0.0, 0.012, M_HULL)
side_plate("statecznik_pas", [(-0.335, 0.17), (-0.405, 0.17), (-0.418, 0.195), (-0.35, 0.195)], 0.0, 0.016, M_RED)
side_plate("statecznik_krawedz", [(-0.38, 0.24), (-0.44, 0.24), (-0.445, 0.25), (-0.385, 0.25)], 0.0, 0.014, M_DARK)
# małe płetwy brzuszne pod silnikiem
both(lambda sx: side_plate("pletwa_%d" % sx, [(-0.30, -0.015), (-0.40, -0.015), (-0.42, -0.06), (-0.38, -0.06)], sx * 0.04, 0.008, M_HULL2))
# działko w dziobie
cyl("dzialko", 0, 0.52, 0.02, 0.005, 0.05, M_DARK, "Y", 8)

# ---------------- oznaczenia ----------------
def text(name, s, x, y, size, rot, m, z=0.035):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = s
    cu.size = size * S
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.extrude = 0.002 * S
    o = bpy.data.objects.new(name, cu)
    o.location = (x * S, y * S, z * S)
    o.rotation_euler = (0, 0, rot)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    for ob in bpy.context.selected_objects:
        ob.select_set(False)
    o.select_set(True)
    bpy.ops.object.convert(target="MESH")
    o = bpy.context.active_object
    o.data.materials.clear()
    o.data.materials.append(m)
    o.parent = root
    return o


text("numer", MARK, -0.30, -0.235, 0.07, 0.0, M_LINE, 0.025)
# znak: planeta z pierścieniem (czerwone koło + ciemny pierścień)
cyl("znak_planeta", 0.30, -0.235, 0.024, 0.028, 0.006, M_RED, "Z", 28)
ring = cyl("znak_pierscien", 0.30, -0.235, 0.026, 0.048, 0.003, M_LINE, "Z", 32)
ring.scale = (1.0, 0.35, 1.0)
ring.rotation_euler = (0, 0, math.radians(25))
hole = cyl("znak_pierscien_srodek", 0.30, -0.235, 0.027, 0.040, 0.003, M_HULL, "Z", 32)
hole.scale = (1.0, 0.27, 1.0)
hole.rotation_euler = (0, 0, math.radians(25))
cyl("znak_planeta_gora", 0.30, -0.235, 0.028, 0.024, 0.003, M_RED, "Z", 28)

# wszystkie części jako jeden obiekt (prościej w grze)
bpy.ops.object.select_all(action="DESELECT")
parts = [o for o in bpy.data.objects if o.type == "MESH"]
for o in parts:
    o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
bpy.ops.object.join()
ship = bpy.context.active_object
ship.name = "mysliwiec"
bpy.ops.object.shade_flat()
bpy.data.objects.remove(root, do_unlink=True)

# ---------------- eksport do gry ----------------
os.makedirs(GODOT_DIR, exist_ok=True)
bpy.ops.export_scene.gltf(filepath=os.path.join(GODOT_DIR, "mysliwiec.glb"), export_format="GLB",
                          use_selection=True, export_apply=True, export_yup=True)
print("PLANETA: zapisano", os.path.join(GODOT_DIR, "mysliwiec.glb"), "trójkąty:",
      sum(len(p.vertices) - 2 for p in ship.data.polygons))

# ---------------- podglądy ----------------
if RENDER:
    os.makedirs(OUT_DIR, exist_ok=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = True
    sc.view_settings.view_transform = "AgX"
    w = bpy.data.worlds.get("World") or bpy.data.worlds.new("World")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.012, 0.014, 0.025, 1)
    bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, -0.35))
    bpy.context.active_object.data.materials.append(mat("grunt", (0.07, 0.07, 0.075), 0.1, 0.8))
    sun = bpy.data.lights.new("slonce", "SUN")
    sun.energy = 3.2
    sun.angle = math.radians(4)
    so = bpy.data.objects.new("slonce", sun)
    sc.collection.objects.link(so)
    so.rotation_euler = Vector((-0.6, 0.5, 1.63)).to_track_quat("Z", "Y").to_euler()
    fill = bpy.data.lights.new("doswietlenie", "SUN")
    fill.energy = 0.8
    fo = bpy.data.objects.new("doswietlenie", fill)
    sc.collection.objects.link(fo)
    fo.rotation_euler = Vector((0.7, -0.4, 0.3)).to_track_quat("Z", "Y").to_euler()
    cam = bpy.data.cameras.new("kamera")
    co = bpy.data.objects.new("kamera", cam)
    sc.collection.objects.link(co)
    sc.camera = co

    def shot(fname, loc, rx, ry, ortho=None, lens=70, target=(0, -0.02, 0.05)):
        sc.render.resolution_x, sc.render.resolution_y = rx, ry
        co.location = Vector(loc) * S
        co.rotation_euler = (Vector(target) * S - co.location).to_track_quat("-Z", "Y").to_euler()
        if ortho:
            cam.type = "ORTHO"
            cam.ortho_scale = ortho * S
        else:
            cam.type = "PERSP"
            cam.lens = lens
        sc.render.filepath = os.path.join(OUT_DIR, fname)
        bpy.ops.render.render(write_still=True)

    shot("mysliwiec_gora.png", (0, -0.02, 3), 1000, 1150, 1.15, target=(0, -0.0199, 0))
    shot("mysliwiec_bok.png", (3, -0.02, 0.07), 1400, 600, 1.12, target=(0, -0.02, 0.07))
    shot("mysliwiec_przod.png", (0, 3, 0.07), 1000, 600, 0.9, target=(0, 0, 0.07))
    shot("mysliwiec_tyl.png", (0, -3, 0.07), 1000, 600, 0.9, target=(0, 0, 0.07))
    shot("mysliwiec_34.png", (1.6, 1.25, 1.0), 1400, 1000)
    print("PLANETA: podglądy w", OUT_DIR)
