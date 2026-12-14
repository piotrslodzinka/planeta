# PLANETA – statek gracza: myśliwiec „Strzała” v1 (Blender 4.2 – 5.x)
#
# v1 (2026-12-14, prośba użytkownika: nowy wygląd myśliwca w klimacie komiksowych statków z lat 80.):
#    własny projekt – płaskie, kanciaste skrzydło w kształcie grotu strzały, długi grzbiet od dzioba po ogon,
#    dwa ciemne bloki silników po bokach grzbietu, stateczniki na końcach skrzydeł, kratki, panele, światełka,
#    czerwone pierścienie na grzbiecie, własne oznaczenia (numer P-1 i znak planety z pierścieniem).
#    Statek symetryczny (gra pokazuje go z góry, przechyla na boki przy skrętach).
# Uruchom: Scripting → Open (ten plik) → Run Script. Albo w tle:
#    blender -b -P planeta_mysliwiec_v1.py -- [--render] [--fast]
# Wynik: GODOT_DIR\mysliwiec.glb (model do gry) i, z --render (lub RENDER = True), podglądy w OUT_DIR:
#    mysliwiec_gora.png (z góry, jak w grze) i mysliwiec_34.png (ujęcie 3/4).
# Osie: Blender +Y = dziób (w Godocie −Z, przód jak dotąd), +Z = góra. Wymiary w metrach gry.

import bpy, bmesh, math, os, sys
from mathutils import Vector

# ---------------- parametry ----------------
LENGTH = 0.92            # długość od dzioba do ogona (m); dawny trójkąt: 0,70
SPAN = 0.84              # rozpiętość (m); dawny trójkąt: 0,78
MARK = "P-1"             # numer na lewym skrzydle
HULL = (0.66, 0.72, 0.86)       # jasny, niebieskawy szary kadłub
HULL2 = (0.55, 0.61, 0.76)      # ciemniejsze płyty
DARK = (0.05, 0.055, 0.07)      # bloki silników
RED = (0.75, 0.06, 0.07)        # pierścienie, oznaczenia
GLOW = (1.0, 0.32, 0.12)        # dysze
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

S = LENGTH / 0.92        # wszystkie liczby niżej są dla długości 0,92 m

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


# ---------------- bryły ----------------
# skrzydło: grot strzały z wcięciem przy ogonie; spód płaski, góra lekko ścięta
WING = [(0.0, 0.16), (0.10, 0.10), (0.42, -0.17), (0.42, -0.27), (0.35, -0.29), (0.29, -0.22),
        (0.14, -0.22), (0.10, -0.29), (0.0, -0.27)]
prism("skrzydlo", WING, 0.0, 0.03, M_HULL, mirror=True, top_inset=0.012)
# ciemniejsze płyty na skrzydle (lekko nad powierzchnią)
both(lambda sx: prism("plyta_%d" % sx, [(sx * x, y) for x, y in [(0.13, 0.02), (0.30, -0.12), (0.30, -0.18), (0.13, -0.18)]],
                      0.03, 0.034, M_HULL2))
# grzbiet: długi kadłub od dzioba po ogon, z ostrym dziobem
SPINE = [(0.0, 0.46), (0.03, 0.40), (0.052, 0.25), (0.055, -0.36), (0.035, -0.46), (0.0, -0.46)]
prism("grzbiet", SPINE, -0.02, 0.07, M_HULL, mirror=True, top_inset=0.02)
prism("grzbiet_gora", [(0.0, 0.30), (0.025, 0.22), (0.028, -0.40), (0.0, -0.40)], 0.07, 0.095, M_HULL2, mirror=True, top_inset=0.01)
# kabina: ciemna szyba w kształcie klina
prism("kabina", [(0.0, 0.25), (0.024, 0.18), (0.026, 0.07), (0.0, 0.05)], 0.07, 0.11, M_GLASS, mirror=True, top_inset=0.012)
# czerwone pierścienie na grzbiecie
for i, y in enumerate((-0.17, -0.205, -0.24)):
    box("pierscien_%d" % i, -0.06, 0.06, y - 0.012, y + 0.012, -0.025, 0.1, M_RED)
# kaczki (małe skrzydełka przy dziobie)
both(lambda sx: prism("kaczka_%d" % sx, [(sx * x, y) for x, y in [(0.05, 0.31), (0.15, 0.25), (0.15, 0.22), (0.05, 0.24)]],
                      0.03, 0.045, M_HULL))


# bloki silników: ciemne, z klinowym przodem, kratkami na górze i dyszą z tyłu
def engine(sx):
    x0, x1 = 0.10, 0.21
    pts = [(x0, 0.02), (x1, -0.04), (x1, -0.30), (x0, -0.30)]
    prism("silnik_%d" % sx, [(sx * x, y) for x, y in pts], -0.03, 0.085, M_DARK, top_inset=0.012)
    for k in range(7):
        y = -0.10 - k * 0.022
        box("kratka_%d_%d" % (sx, k), *sorted((sx * 0.125, sx * 0.19)), y, y + 0.009, 0.085, 0.092, M_LINE)
    for k, m in enumerate(M_LIGHTS):
        y = -0.03 - k * 0.022
        box("lampka_s_%d_%d" % (sx, k), *sorted((sx * 0.18, sx * 0.195)), y - 0.012, y, 0.085, 0.09, m)
    cyl("dysza_%d" % sx, sx * 0.155, -0.305, 0.028, 0.04, 0.02, M_GLOW, "Y")
    cyl("dysza_obr_%d" % sx, sx * 0.155, -0.30, 0.028, 0.048, 0.016, M_DARK, "Y")


both(engine)


# stateczniki pionowe na końcach skrzydeł (kanciaste płetwy)
def fin(sx):
    bm = bmesh.new()
    prof = [(-0.29, 0.0), (-0.17, 0.0), (-0.25, 0.09), (-0.31, 0.09)]
    t = 0.008
    vs = [bm.verts.new((sx * 0.415 * S - t * S / 2, y * S, z * S)) for y, z in prof]
    f = bm.faces.new(vs)
    ext = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)]:
        v.co.x += t * S
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("statecznik_%d" % sx)
    bm.to_mesh(me)
    bm.free()
    link(bpy.data.objects.new("statecznik_%d" % sx, me), M_HULL)
    box("statecznik_pas_%d" % sx, sx * 0.415 - 0.006, sx * 0.415 + 0.006, -0.30, -0.26, 0.065, 0.08, M_RED)


both(fin)
# ogon: mały poziomy statecznik na końcu grzbietu
prism("ogon", [(0.0, -0.36), (0.10, -0.42), (0.10, -0.46), (0.0, -0.44)], 0.02, 0.04, M_HULL, mirror=True)
# szpic (antena / działko) na dziobie i lufy pod skrzydłami
cyl("dzialko", 0, 0.47, 0.025, 0.008, 0.06, M_DARK, "Y", 10)
both(lambda sx: cyl("lufa_%d" % sx, sx * 0.30, -0.05, 0.0, 0.007, 0.14, M_DARK, "Y", 10))

# linie paneli (cienkie ciemne paski) i okrągła kratka na prawym skrzydle
for sx in (1, -1):
    box("linia_a_%d" % sx, *sorted((sx * 0.07, sx * 0.075)), -0.24, 0.06, 0.018, 0.033, M_LINE)
    box("linia_b_%d" % sx, *sorted((sx * 0.22, sx * 0.38)), -0.205, -0.20, 0.018, 0.033, M_LINE)
    box("linia_c_%d" % sx, *sorted((sx * 0.31, sx * 0.315)), -0.20, -0.13, 0.018, 0.033, M_LINE)
cyl("kratka_okr", 0.32, -0.235, 0.028, 0.035, 0.012, M_LINE, "Z", 28)
for k in range(5):
    y = -0.258 + k * 0.0115
    w = math.sqrt(max(0.0, 0.03 ** 2 - (y + 0.235) ** 2))
    box("kratka_okr_%d" % k, 0.32 - w, 0.32 + w, y - 0.0035, y + 0.0035, 0.033, 0.037, M_HULL2)
# światełka na lewym skrzydle
for k, m in enumerate(M_LIGHTS):
    box("lampka_%d" % k, -0.36 + k * 0.022, -0.346 + k * 0.022, -0.19, -0.17, 0.028, 0.034, m)

# ---------------- oznaczenia ----------------
def text(name, s, x, y, size, rot, m):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = s
    cu.size = size * S
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.extrude = 0.002 * S
    o = bpy.data.objects.new(name, cu)
    o.location = (x * S, y * S, 0.035 * S)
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


text("numer", MARK, -0.25, -0.15, 0.075, 0.0, M_LINE)
# znak: planeta z pierścieniem (czerwone koło + ciemny pierścień)
cyl("znak_planeta", 0.24, -0.08, 0.032, 0.028, 0.006, M_RED, "Z", 28)
ring = cyl("znak_pierscien", 0.24, -0.08, 0.034, 0.048, 0.003, M_LINE, "Z", 32)
ring.scale = (1.0, 0.35, 1.0)
ring.rotation_euler = (0, 0, math.radians(25))
hole = cyl("znak_pierscien_srodek", 0.24, -0.08, 0.035, 0.040, 0.003, M_HULL, "Z", 32)
hole.scale = (1.0, 0.27, 1.0)
hole.rotation_euler = (0, 0, math.radians(25))
cyl("znak_planeta_gora", 0.24, -0.08, 0.036, 0.024, 0.003, M_RED, "Z", 28)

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
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "AgX"
    w = bpy.data.worlds.get("World") or bpy.data.worlds.new("World")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.012, 0.014, 0.025, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    # podłoże w kolorze płyt Przedpola (cień jak w grze)
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, -0.35))
    bpy.context.active_object.data.materials.append(mat("grunt", (0.07, 0.07, 0.075), 0.1, 0.8))
    sun = bpy.data.lights.new("slonce", "SUN")
    sun.energy = 3.2
    sun.angle = math.radians(4)
    so = bpy.data.objects.new("slonce", sun)
    sc.collection.objects.link(so)
    so.rotation_euler = Vector((-0.6, 0.5, 1.63)).to_track_quat("Z", "Y").to_euler()
    cam = bpy.data.cameras.new("kamera")
    co = bpy.data.objects.new("kamera", cam)
    sc.collection.objects.link(co)
    sc.camera = co
    sc.render.resolution_x, sc.render.resolution_y = 1000, 1100
    # z góry (jak w grze)
    cam.type = "ORTHO"
    cam.ortho_scale = 1.15 * S
    co.location = (0, -0.02 * S, 3)
    co.rotation_euler = (0, 0, 0)
    sc.render.filepath = os.path.join(OUT_DIR, "mysliwiec_gora.png")
    bpy.ops.render.render(write_still=True)
    # 3/4
    cam.type = "PERSP"
    cam.lens = 70
    sc.render.resolution_x, sc.render.resolution_y = 1400, 1000
    co.location = Vector((1.6, 1.25, 1.15)) * S
    co.rotation_euler = (-co.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(OUT_DIR, "mysliwiec_34.png")
    bpy.ops.render.render(write_still=True)
    print("PLANETA: podglądy w", OUT_DIR)
