extends "res://main.gd"
# PLANETA – próba perspektywy (v0.1): te same zasady gry co main.gd, ale świat w 3D:
# obecne płaskie kafle Przedpola leżą na ziemi, kamera leci za graczem pochylona ok. 50°,
# statek i myśliwce lecą 3,5 m nad gruntem, cienie rzuca słońce (kierunek jak w renderze v15).
# Ściany obiektów są jeszcze płaskie (to tylko obrazek na ziemi) – docelowo scena 3D z Blendera.

const VERSION_P := "próba perspektywy v0.1"
const LH := 1600.0                    # długość pola gry w jednostkach gry (16 m)
const TILE_M := 18.0
const CAM_PITCH := 56.0               # pochylenie kamery od poziomu (stopnie)
const CAM_HEIGHT := 19.0              # wysokość kamery nad gruntem (m)
const CAM_BACK := 1.1                 # kamera za dolną krawędzią pola gry (m)
const CAM_FOV := 32.0                # kąt widzenia w poziomie (stopnie)

var rig: Node3D
var cam: Camera3D
var ship_mi: MeshInstance3D
var fspr: Array[Sprite3D] = []
var mm_shots: MultiMeshInstance3D
var mm_eshots: MultiMeshInstance3D
var mm_parts: MultiMeshInstance3D
var overlay: Node2D


func _ready() -> void:
	super._ready()
	for n in [L_ground, L_plsh, L_plates, obj_sh, L_haze, L_act]:
		n.visible = false
	_build_world()
	var cl := CanvasLayer.new()
	add_child(cl)
	overlay = Node2D.new()
	overlay.draw.connect(_draw_overlay)
	cl.add_child(overlay)


func _resize() -> void:
	H = LH


# punkt ekranu -> punkt na płaszczyźnie lotu (3,5 m) -> współrzędne gry
func _to_logic(p: Vector2) -> Vector2:
	if cam == null:
		return p
	var o := cam.project_ray_origin(p)
	var d := cam.project_ray_normal(p)
	if abs(d.y) < 0.001:
		return ship
	var w := o + d * ((ALT_M() - o.y) / d.y)
	return Vector2((w.x + 4.5) * 100.0, H + scroll + w.z * 100.0)


func ALT_M() -> float:
	return 3.5


func _world(p: Vector2, y: float) -> Vector3:
	return Vector3(p.x / 100.0 - 4.5, y, -(scroll + H - p.y) / 100.0)


func _tex_mat(tex: Texture2D, tint: Color) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.albedo_texture = tex
	m.albedo_color = tint
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	m.alpha_scissor_threshold = 0.5
	m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
	m.specular_mode = BaseMaterial3D.SPECULAR_DISABLED
	m.roughness = 1.0
	return m


func _flat_mat(col: Color) -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.albedo_color = col
	m.vertex_color_use_as_albedo = true
	m.cull_mode = BaseMaterial3D.CULL_DISABLED
	return m


func _build_world() -> void:
	var w3 := Node3D.new()
	add_child(w3)
	var env := Environment.new()
	env.background_mode = Environment.BG_COLOR
	env.background_color = Color("070b18")
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color.WHITE
	env.ambient_light_energy = 0.5
	env.tonemap_mode = Environment.TONE_MAPPER_LINEAR
	env.fog_enabled = true
	env.fog_light_color = Color(0.16, 0.12, 0.13)
	env.fog_density = 0.012
	var we := WorldEnvironment.new()
	we.environment = env
	w3.add_child(we)
	# słońce: kierunek z renderu (Blender 0,6 / −0,5 / −1,63 -> Godot x, z, −y)
	var sun := DirectionalLight3D.new()
	w3.add_child(sun)
	sun.look_at_from_position(Vector3.ZERO, Vector3(0.6, -1.63, 0.5), Vector3.UP)
	sun.light_energy = 0.55
	sun.shadow_enabled = true
	sun.directional_shadow_mode = DirectionalLight3D.SHADOW_ORTHOGONAL
	sun.directional_shadow_max_distance = 45.0
	# kafle Przedpola (dwa okrążenia, żeby w oddali nie kończyła się ziemia) i grunt pod nimi
	for lap in 2:
		for i in NT:
			var mi := MeshInstance3D.new()
			var pm := PlaneMesh.new()
			pm.size = Vector2(9.0, TILE_M)
			mi.mesh = pm
			mi.material_override = _tex_mat(tiles[i], Color(0.85, 0.85, 0.85))
			mi.position = Vector3(0, 0, -((lap * NT + i) * TILE_M + TILE_M / 2))
			w3.add_child(mi)
	var g := MeshInstance3D.new()
	var gm := PlaneMesh.new()
	gm.size = Vector2(72.0, 2 * NT * TILE_M + 60.0)
	g.mesh = gm
	var gmat := _tex_mat(ground_tex, Color(0.55, 0.55, 0.55))
	gmat.transparency = BaseMaterial3D.TRANSPARENCY_DISABLED
	gmat.uv1_scale = Vector3(72.0 / 9.0, gm.size.y / TILE_M, 1)
	g.material_override = gmat
	g.position = Vector3(0, -0.3, -gm.size.y / 2 + 30.0)
	g.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	w3.add_child(g)
	# kamera na „wózku” jadącym razem z przewijaniem
	rig = Node3D.new()
	w3.add_child(rig)
	cam = Camera3D.new()
	cam.keep_aspect = Camera3D.KEEP_WIDTH
	cam.fov = CAM_FOV
	cam.far = 200.0
	cam.position = Vector3(0, CAM_HEIGHT, CAM_BACK)
	cam.rotation_degrees = Vector3(-CAM_PITCH, 0, 0)
	rig.add_child(cam)
	cam.current = true
	# statek gracza: trójkąt w dwóch odcieniach, płasko nad ziemią
	var base := SHIP_COL
	var right := base.lerp(Color.WHITE, 0.25)
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	for v in [[Vector3(0, 0, -0.35), base], [Vector3(-0.39, 0, 0.35), base], [Vector3(0, 0, 0.35), base],
			[Vector3(0, 0, -0.35), right], [Vector3(0, 0, 0.35), right], [Vector3(0.39, 0, 0.35), right],
			[Vector3(0, 0, -0.35), base], [Vector3(0, 0, 0.35), base], [Vector3(-0.39, 0, 0.35), base],
			[Vector3(0, 0, -0.35), right], [Vector3(0.39, 0, 0.35), right], [Vector3(0, 0, 0.35), right]]:
		st.set_color(v[1])
		st.add_vertex(v[0])
	ship_mi = MeshInstance3D.new()
	ship_mi.mesh = st.commit()
	ship_mi.material_override = _flat_mat(Color.WHITE)
	w3.add_child(ship_mi)
	# myśliwce: grafika f1 leżąca płasko (jak z góry), rzuca cień
	for i in 12:
		var s := Sprite3D.new()
		s.texture = f1_tex
		s.axis = Vector3.AXIS_Y
		s.pixel_size = F_SIZE / 100.0 / f1_tex.get_width()
		s.shaded = false
		s.double_sided = true
		s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
		s.visible = false
		w3.add_child(s)
		fspr.append(s)
	mm_shots = _mm(BoxMesh.new(), Vector3(0.06, 0.02, 0.22), Color("9fe8ff"), w3)
	mm_eshots = _mm(SphereMesh.new(), Vector3(0.16, 0.16, 0.16), Color("ffe11a"), w3)
	mm_parts = _mm(BoxMesh.new(), Vector3(0.06, 0.06, 0.06), Color.WHITE, w3)
	mm_parts.multimesh.use_colors = true


func _mm(mesh: PrimitiveMesh, size: Vector3, col: Color, parent: Node3D) -> MultiMeshInstance3D:
	if mesh is BoxMesh:
		mesh.size = size
	elif mesh is SphereMesh:
		mesh.radius = size.x / 2
		mesh.height = size.y
	mesh.material = _flat_mat(col)
	var m := MultiMesh.new()
	m.transform_format = MultiMesh.TRANSFORM_3D
	m.mesh = mesh
	var mi := MultiMeshInstance3D.new()
	mi.multimesh = m
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	parent.add_child(mi)
	return mi


func _process(dt: float) -> void:
	super._process(dt)
	if rig == null:
		return
	rig.position = Vector3(0, 0, -scroll / 100.0)
	var blink: bool = inv > 0 and inv < 100 and int(inv * 10) % 2 == 1
	ship_mi.visible = alive and not blink
	ship_mi.position = _world(ship, 3.5)
	ship_mi.rotation = Vector3(0, 0, clamp(-ship_vx / 600.0, -1.0, 1.0) * 0.5)
	var k := 0
	for f in fl:
		if f.out or f.t < 0 or k >= fspr.size():
			continue
		var s := fspr[k]
		k += 1
		s.visible = true
		s.position = _world(f.pos, 3.5)
		s.rotation = Vector3(0, PI - (f.head - PI / 2), 0)
		var rc := cos(f.roll)
		s.scale = Vector3(max(0.08, abs(rc)), 1, 1)
		s.modulate = Color.WHITE if rc >= 0 else Color(0.5, 0.5, 0.5)
	for i in range(k, fspr.size()):
		fspr[i].visible = false
	_fill(mm_shots.multimesh, shots.map(func(p): return _world(p, 3.5)))
	_fill(mm_eshots.multimesh, eshots.map(func(e): return _world(e.pos, 3.5)))
	var pm := mm_parts.multimesh
	pm.instance_count = parts.size()
	for i in parts.size():
		pm.set_instance_transform(i, Transform3D(Basis(), _world(parts[i].pos, 3.5)))
		var c: Color = parts[i].col
		c.a = clamp(parts[i].t * 2.0, 0.0, 1.0)
		pm.set_instance_color(i, c)
	overlay.queue_redraw()


func _fill(m: MultiMesh, pts: Array) -> void:
	m.instance_count = pts.size()
	for i in pts.size():
		m.set_instance_transform(i, Transform3D(Basis(), pts[i]))


func _draw_overlay() -> void:
	var vh := get_viewport_rect().size.y
	for f in floats:
		overlay.draw_string(font, Vector2(0, vh * 0.3 - f[2] * 40.0), f[1], HORIZONTAL_ALIGNMENT_CENTER, W, 52, Color("ffc61a"))
	overlay.draw_string(font, Vector2(0, vh - 24), VERSION_P, HORIZONTAL_ALIGNMENT_CENTER, W, 22, Color(1, 1, 1, 0.5))
	if over:
		overlay.draw_rect(Rect2(0, 0, W, vh), Color(0, 0, 0, 0.6))
		overlay.draw_string(font, Vector2(0, vh / 2 - 30), "KONIEC GRY", HORIZONTAL_ALIGNMENT_CENTER, W, 72, Color.WHITE)
		overlay.draw_string(font, Vector2(0, vh / 2 + 50), "Wynik: %d – dotknij, by zagrać ponownie" % score, HORIZONTAL_ALIGNMENT_CENTER, W, 34, Color("e8eefc"))
