# PLANETA – modele jednostek do gry v1 (Blender 4.2 – 5.x)
#
# v1 (2026-12-16, prośba użytkownika): nowa wroga jednostka „Taran” – cięższa i mocniejsza od myśliwca, opancerzona,
#    z dwoma działkami na skrzydłach – oraz dwa błękitne pojazdy jeżdżące po drogach: łazik i czołg.
#    Błękitny = obiekt, który będzie można zestrzelić.
# Uruchom: Scripting → Open (ten plik) → Run Script. Albo w tle:
#    blender -b -P planeta_modele_v1.py -- [--render] [--fast]
# Wynik: GODOT_DIR\modele.glb (obiekty: taran, lazik, czolg) i, z --render, podglądy w OUT_DIR.
# Osie: Blender +Y = przód (w Godocie −Z), +Z = góra. Wymiary w metrach gry (1 m = 100 jednostek).

import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix

# ---------------- parametry ----------------
TARAN_SCALE = 1.0                  # 1 = rozpiętość 1,46 m, długość 1,3 m (myśliwiec wroga: 0,94 m)
VEH_SCALE = 1.15                   # 1 = czołg 0,58 × 0,28 m, łazik 0,39 × 0,23 m (droga 0,6 m, dwa pasy)
HULL = (0.42, 0.030, 0.022)        # ciemna czerwień – ta sama rodzina co myśliwce
HULL2 = (0.24, 0.016, 0.014)       # ciemniejsze pola
ARMOR = (0.17, 0.18, 0.205)        # stalowe płyty pancerza
ARMOR2 = (0.30, 0.32, 0.36)        # jaśniejsze krawędzie pancerza
DARK = (0.018, 0.018, 0.022)
AMBER = (1.0, 0.42, 0.04)
BLUE = (0.11, 0.38, 0.62)          # błękit obiektów do zestrzelenia (w świetle gry wychodzi taki jak zbiorniki: #70c4f3)
BLUE2 = (0.065, 0.25, 0.44)
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render", "modele")
GODOT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "godot", "assets", "modele")
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
RENDER = "--render" in args
SAMPLES = 16 if "--fast" in args else 64

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
SC = bpy.context.scene.collection


def mat(name, col, metal=0.2, rough=0.5, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*col, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


M = dict(hull=mat("kadlub", HULL), hull2=mat("kadlub2", HULL2), armor=mat("pancerz", ARMOR, 0.35, 0.45),
         armor2=mat("pancerz2", ARMOR2, 0.35, 0.45), dark=mat("ciemny", DARK, 0.2, 0.6), amber=mat("dysza", AMBER, 0, 0.5, 5.0),
         glass=mat("szyba", (0.9, 0.5, 0.08), 0, 0.15, 0.8), blue=mat("blekit", BLUE, 0.0, 0.6), blue2=mat("blekit2", BLUE2, 0.0, 0.6))
PARTS = []


def add(bm, m):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("cz")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M[m])
    o = bpy.data.objects.new("cz", me)
    SC.objects.link(o)
    PARTS.append(o)
    return o


def slab(pts, z0, z1, m, cut=0.0, mirror=False):
    """bryła z wielokąta; cut = ścięta górna krawędź (45°); mirror = druga sztuka po lewej stronie"""
    for sx in ((1, -1) if mirror else (1,)):
        q = [(x * sx, y) for x, y in pts]
        if sum(q[i][0] * q[(i + 1) % len(q)][1] - q[(i + 1) % len(q)][0] * q[i][1] for i in range(len(q))) < 0:
            q = q[::-1]
        bm = bmesh.new()
        n = len(q)
        lo = [bm.verts.new((x, y, z0)) for x, y in q]
        md = [bm.verts.new((x, y, z1 - cut)) for x, y in q]
        rings = [lo, md]
        if cut:
            ins = []
            for i in range(n):
                a, b, c = Vector(q[i - 1]), Vector(q[i]), Vector(q[(i + 1) % n])
                d1, d2 = (b - a).normalized(), (c - b).normalized()
                n1, n2 = Vector((-d1.y, d1.x)), Vector((-d2.y, d2.x))
                k = (n1 + n2) / max(0.35, 1 + n1.dot(n2))
                ins.append(b + k * cut)
            rings.append([bm.verts.new((p.x, p.y, z1)) for p in ins])
        bm.faces.new(lo[::-1])
        bm.faces.new(rings[-1])
        for a, b in zip(rings, rings[1:]):
            for i in range(n):
                bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
        add(bm, m)


def box(x0, x1, y0, y1, z0, z1, m, cut=0.0, mirror=False):
    slab([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1, m, cut, mirror)


def tube(x, z, y0, y1, r0, r1, m, seg=14, mirror=False):
    """leżący walec / stożek wzdłuż osi Y"""
    for sx in ((1, -1) if mirror else (1,)):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r0, radius2=r1, depth=abs(y1 - y0),
                              matrix=Matrix.Translation((x * sx, (y0 + y1) / 2, z)) @ Matrix.Rotation(-math.pi / 2, 4, "X"))
        add(bm, m)


def disc(x, y, z0, z1, r, m, seg=18, mirror=False):
    for sx in ((1, -1) if mirror else (1,)):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=z1 - z0,
                              matrix=Matrix.Translation((x * sx, y, (z0 + z1) / 2)))
        add(bm, m)


def finish(name, scale):
    global PARTS
    bpy.ops.object.select_all(action="DESELECT")
    for o in PARTS:
        o.select_set(True)
    bpy.context.view_layer.objects.active = PARTS[0]
    bpy.ops.object.join()
    ob = bpy.context.active_object
    ob.name = ob.data.name = name
    ob.data.transform(Matrix.Scale(scale, 4))
    bpy.ops.object.shade_flat()
    PARTS = []
    print("PLANETA: %s – trójkąty %d, wymiary %s" % (name, sum(len(p.vertices) - 2 for p in ob.data.polygons), tuple(round(v, 2) for v in ob.dimensions)))
    return ob


# ---------------- „Taran”: ciężka, opancerzona jednostka ----------------
# skrzydła: grube, krótkie, z pancerzem na krawędzi natarcia
slab([(0.14, 0.20), (0.50, 0.14), (0.73, -0.02), (0.73, -0.26), (0.52, -0.36), (0.14, -0.40)], -0.045, 0.045, "hull", 0.02, True)
slab([(0.16, 0.25), (0.50, 0.19), (0.75, 0.02), (0.75, -0.09), (0.50, 0.06), (0.16, 0.11)], -0.055, 0.062, "armor", 0.018, True)
slab([(0.22, -0.22), (0.34, -0.23), (0.34, -0.37), (0.22, -0.385)], 0.04, 0.058, "hull2", 0.006, True)
slab([(0.60, -0.14), (0.70, -0.16), (0.70, -0.25), (0.60, -0.29)], 0.04, 0.062, "armor2", 0.008, True)
# kadłub: szeroki, kanciasty, tępy dziób
slab([(0, 0.62), (0.085, 0.60), (0.17, 0.44), (0.21, 0.10), (0.21, -0.34), (0.16, -0.50), (-0.16, -0.50), (-0.21, -0.34), (-0.21, 0.10),
      (-0.17, 0.44), (-0.085, 0.60)], -0.09, 0.10, "hull", 0.045)
# pancerz: klin na dziobie, płyty boczne i grzbietowe z odstępami
slab([(0, 0.66), (0.10, 0.63), (0.16, 0.49), (0.06, 0.44), (-0.06, 0.44), (-0.16, 0.49), (-0.10, 0.63)], -0.06, 0.115, "armor", 0.035)
slab([(0.115, 0.40), (0.205, 0.36), (0.235, 0.12), (0.135, 0.12)], -0.02, 0.135, "armor", 0.025, True)
slab([(0.135, 0.085), (0.24, 0.085), (0.24, -0.16), (0.135, -0.16)], -0.02, 0.14, "armor", 0.025, True)
box(-0.10, 0.10, -0.12, 0.06, 0.09, 0.165, "armor", 0.03)
box(-0.085, 0.085, -0.34, -0.15, 0.09, 0.15, "armor2", 0.025)
# wąska, opancerzona szczelina kabiny
slab([(0, 0.41), (0.05, 0.38), (0.06, 0.15), (-0.06, 0.15), (-0.05, 0.38)], 0.09, 0.15, "hull2", 0.02)
slab([(0.0, 0.37), (0.032, 0.35), (0.036, 0.24), (-0.036, 0.24), (-0.032, 0.35)], 0.14, 0.158, "glass", 0.006)
# dwa duże silniki z tyłu
tube(0.125, 0.03, -0.22, -0.56, 0.085, 0.095, "armor", 14, True)
tube(0.125, 0.03, -0.55, -0.60, 0.085, 0.072, "dark", 14, True)
tube(0.125, 0.03, -0.585, -0.612, 0.060, 0.055, "amber", 14, True)
for yy in (-0.30, -0.38, -0.46):
    tube(0.125, 0.03, yy - 0.012, yy + 0.012, 0.102, 0.102, "dark", 14, True)
slab([(0.02, -0.30), (0.04, -0.30), (0.04, -0.52), (0.02, -0.56)], 0.08, 0.20, "hull2", 0.0, True)
# działka na skrzydłach: obudowa, tarcza, gruba lufa z hamulcem wylotowym
box(0.40, 0.56, -0.24, 0.20, -0.07, 0.115, "armor", 0.035, True)
box(0.425, 0.535, -0.16, 0.06, 0.10, 0.145, "hull", 0.015, True)
tube(0.48, 0.03, 0.18, 0.28, 0.062, 0.052, "armor2", 12, True)
tube(0.48, 0.03, 0.26, 0.50, 0.030, 0.030, "dark", 12, True)
tube(0.48, 0.03, 0.46, 0.53, 0.044, 0.044, "armor2", 12, True)
tube(0.48, 0.03, 0.528, 0.535, 0.026, 0.026, "dark", 12, True)
disc(0.48, -0.20, 0.11, 0.125, 0.035, "dark", 12, True)
# znaki ostrzegawcze na końcach skrzydeł
box(0.735, 0.765, -0.27, 0.0, -0.06, 0.075, "armor2", 0.01, True)
taran = finish("taran", TARAN_SCALE)

# ---------------- łazik ----------------
for yy in (0.115, -0.115):
    tube(0.0, 0.045, 0, 0, 0.001, 0.001, "dark") if False else None
    for sx in (1, -1):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=0.05, radius2=0.05, depth=0.04,
                              matrix=Matrix.Translation((0.095 * sx, yy, 0.05)) @ Matrix.Rotation(math.pi / 2, 4, "Y"))
        add(bm, "dark")
slab([(0.075, 0.19), (0.09, 0.15), (0.09, -0.17), (0.075, -0.185), (-0.075, -0.185), (-0.09, -0.17), (-0.09, 0.15), (-0.075, 0.19)], 0.045, 0.115, "blue", 0.015)
box(-0.078, 0.078, -0.13, 0.045, 0.11, 0.18, "blue", 0.03)
box(-0.065, 0.065, 0.035, 0.06, 0.115, 0.16, "dark", 0.01)
box(-0.06, 0.06, -0.10, 0.01, 0.178, 0.186, "blue2", 0.004)
box(-0.035, 0.035, -0.205, -0.18, 0.06, 0.13, "dark", 0.01)
lazik = finish("lazik", VEH_SCALE)

# ---------------- czołg ----------------
box(0.085, 0.135, -0.24, 0.24, 0.0, 0.085, "dark", 0.02, True)
slab([(0.10, 0.21), (0.10, -0.22), (-0.10, -0.22), (-0.10, 0.21)], 0.03, 0.12, "blue", 0.02)
box(0.082, 0.138, -0.215, 0.20, 0.08, 0.1, "blue2", 0.008, True)
box(-0.07, 0.07, -0.205, -0.13, 0.115, 0.13, "dark", 0.004)
slab([(0.05, 0.09), (0.085, 0.03), (0.08, -0.09), (0.045, -0.12), (-0.045, -0.12), (-0.08, -0.09), (-0.085, 0.03), (-0.05, 0.09)], 0.115, 0.19, "blue", 0.025)
tube(0.0, 0.155, 0.07, 0.32, 0.014, 0.013, "blue", 10)
tube(0.0, 0.155, 0.30, 0.345, 0.02, 0.02, "blue2", 10)
disc(0.03, -0.045, 0.185, 0.2, 0.028, "blue2", 12)
czolg = finish("czolg", VEH_SCALE)

os.makedirs(GODOT_DIR, exist_ok=True)
bpy.ops.object.select_all(action="DESELECT")
for o in (taran, lazik, czolg):
    o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.join(GODOT_DIR, "modele.glb"), export_format="GLB", use_selection=True, export_yup=True)
print("PLANETA: zapisano", os.path.join(GODOT_DIR, "modele.glb"))

if RENDER:
    os.makedirs(OUT_DIR, exist_ok=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = True
    w = bpy.data.worlds.get("World") or bpy.data.worlds.new("World")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.05, 0.055, 0.075, 1)
    lazik.location = (3, 0, -0.35)
    czolg.location = (3.4, 0, -0.35)
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, -0.35))
    M["grunt"] = mat("grunt", (0.02, 0.02, 0.10), 0.0, 0.7)
    bpy.context.active_object.data.materials.append(M["grunt"])
    sun = bpy.data.lights.new("slonce", "SUN")
    sun.energy = 3.5
    sun.angle = math.radians(4)
    so = bpy.data.objects.new("slonce", sun)
    SC.objects.link(so)
    so.rotation_euler = Vector((-0.6, 0.5, 1.63)).to_track_quat("Z", "Y").to_euler()
    cam = bpy.data.cameras.new("kamera")
    co = bpy.data.objects.new("kamera", cam)
    SC.objects.link(co)
    sc.camera = co

    def shot(fname, loc, target, rx, ry, ortho=None, lens=70):
        sc.render.resolution_x, sc.render.resolution_y = rx, ry
        co.location = Vector(loc)
        co.rotation_euler = (Vector(target) - co.location).to_track_quat("-Z", "Y").to_euler()
        cam.type = "ORTHO" if ortho else "PERSP"
        if ortho:
            cam.ortho_scale = ortho
        cam.lens = lens
        sc.render.filepath = os.path.join(OUT_DIR, fname)
        bpy.ops.render.render(write_still=True)

    shot("taran_gora.png", (0, 0.0, 3), (0, 0.0001, 0), 1000, 900, 1.7)
    shot("taran_34.png", (1.9, 1.9, 1.5), (0, 0, 0), 1200, 900, lens=58)
    shot("pojazdy_34.png", (3.9, 0.85, 0.55), (3.2, 0, -0.28), 1200, 800, lens=62)
