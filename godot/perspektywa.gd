extends "res://main.gd"
# PLANETA – próba perspektywy (v0.2): te same zasady gry co main.gd, ale świat w 3D:
# obecne płaskie kafle Przedpola leżą na ziemi, kamera leci za graczem pochylona ok. 72°,
# statek i myśliwce lecą 3,5 m nad gruntem, cienie rzuca słońce (kierunek jak w renderze v15).
# v0.3: kamera wyżej i bardziej z góry, węższy kąt widzenia – myśliwce u góry ekranu tylko ok. 1/4 mniejsze niż na dole (v0.2: o połowę).
# v0.2: pole gry dopasowane do kadru – od dołu ekranu do paska wyniku (wcześniej tylko dolna połowa).
# v0.4: zamiast płaskich kafli scena 3D z Blendera (skrypt v16, assets/przedpole/przedpole.glb): światło wypalone
#       w teksturach, obiekty do zniszczenia (DS_…) osobno; gdy sceny brak – płaskie kafle jak w v0.3.
# v0.6 (próba, osobna aplikacja „PLANETA światło”, cecha eksportu „swiatlo” albo --live): światło na żywo jak w Blenderze –
#       scena z Blendera v18 bez wypalonego światła (assets/przedpole_live: kolor, ORM, nierówności); słońce w tym samym
#       kierunku, niebo city.exr jako światło otoczenia i odbicia, tonowanie AgX jak w Blenderze. v0.5 zostaje bez zmian.
# v0.7: statek gracza = model 3D z Blendera (skrypt planeta_mysliwiec_v1.py, assets/mysliwiec/mysliwiec.glb) zamiast trójkąta;
#       oświetla go słońce gry i rzuca prawdziwy cień; gdy modelu brak – trójkąt jak dotąd.

const VERSION_P := "próba perspektywy v0.7.1 – myśliwiec v2"
const SHIP_3D := "res://assets/mysliwiec/mysliwiec.glb"
const TILE_M := 18.0
const SCENE_3D := "res://assets/przedpole/przedpole.glb"
const SCENE_LIVE := "res://assets/przedpole_live/przedpole.glb"   # v0.6: scena bez wypalonego światła
const VERSION_LIVE := "próba światła na żywo v0.6"
const LIVE_SUN := 2.0                 # siła słońca (Blender: 3,2 W/m²)
const LIVE_SKY := 1.5                 # siła nieba jako światła otoczenia (Blender: HDRI 0,3)
const LIVE_REFL := 3.0                # siła nieba w odbiciach
const LIVE_EXP := 1.0                 # ekspozycja
const SKY_TEX := preload("res://assets/sky_city.hdr")   # niebo do odbić – ten sam obraz co w Blenderze (city.exr z Blendera, CC0, odbarwione jak w v15)
const BL_K := 1.0 / 0.9396926     # metry gruntu w Blenderze na metr przewijania (kafel 18 m = 19,16 m gruntu)
const CAM_PITCH := 72.0               # pochylenie kamery od poziomu (stopnie); v0.2: 62, v0.1: 56
const CAM_HEIGHT := 25.0              # wysokość kamery nad gruntem (m)
const CAM_FOV := 24.0                 # kąt widzenia w poziomie (stopnie)
const PLAY_TOP := 0.07                # górna krawędź pola gry (ułamek wysokości ekranu, pod paskiem wyniku)
const PLAY_BOTTOM := 0.99             # dolna krawędź pola gry

var rig: Node3D
var cam: Camera3D
var near_z := 0.0                     # dolna krawędź pola gry względem kamery (m, oś z)
var ship_mi: Node3D
var fspr: Array[Sprite3D] = []
var mm_shots: MultiMeshInstance3D
var mm_eshots: MultiMeshInstance3D
var mm_parts: MultiMeshInstance3D
var overlay: Node2D
var _fit_h := -1.0
var k_scroll := 1.0                   # 1 = płaskie kafle; BL_K = scena 3D z Blendera
var ds_nodes := {}                    # obiekty do zniszczenia ze sceny 3D: nazwa -> MeshInstance3D
var live := false                     # v0.6: światło na żywo


func _ready() -> void:
	live = (OS.has_feature("swiatlo") or "--live" in OS.get_cmdline_user_args()) and ResourceLoader.exists(SCENE_LIVE)
	skip_2d = live or ResourceLoader.exists(SCENE_3D)
	super._ready()
	for n in [L_ground, L_plsh, L_plates, obj_sh, L_haze, L_act]:
		n.visible = false
	_build_world()
	var cl := CanvasLayer.new()
	add_child(cl)
	overlay = Node2D.new()
	overlay.draw.connect(_draw_overlay)
	cl.add_child(overlay)
	_resize()
	ship = Vector2(W / 2, H * 0.84)
	target = ship


# pole gry = to, co kamera widzi na wysokości lotu, od dołu ekranu do paska wyniku
func _resize() -> void:
	var vh := get_viewport_rect().size.y
	if cam == null:
		H = 1600.0
		return
	if abs(vh - _fit_h) < 0.5:
		return
	_fit_h = vh
	var zn := _hit(Vector2(W / 2, vh * PLAY_BOTTOM)).z - rig.position.z
	var zf := _hit(Vector2(W / 2, vh * PLAY_TOP)).z - rig.position.z
	near_z = zn
	H = (zn - zf) * 100.0


func _hit(p: Vector2) -> Vector3:
	var o := cam.project_ray_origin(p)
	var d := cam.project_ray_normal(p)
	if abs(d.y) < 0.001:
		return o
	return o + d * ((3.5 - o.y) / d.y)


# punkt ekranu -> punkt na płaszczyźnie lotu (3,5 m) -> współrzędne gry
func _to_logic(p: Vector2) -> Vector2:
	if cam == null:
		return p
	var w := _hit(p)
	return Vector2((w.x + 4.5) * 100.0, H - (rig.position.z + near_z - w.z) * 100.0)


func _world(p: Vector2, y: float) -> Vector3:
	return Vector3(p.x / 100.0 - 4.5, y, -_sz() + near_z - (H - p.y) / 100.0)


func _sz() -> float:
	return scroll / 100.0 * k_scroll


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
	env.fog_density = 0.006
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
	if live:
		env.background_color = Color(0.05, 0.04, 0.05)
		var sky := Sky.new()
		var psm := PanoramaSkyMaterial.new()
		psm.panorama = SKY_TEX
		sky.sky_material = psm
		env.sky = sky
		env.ambient_light_source = Environment.AMBIENT_SOURCE_SKY
		env.ambient_light_energy = LIVE_SKY
		env.reflected_light_source = Environment.REFLECTION_SOURCE_SKY
		env.tonemap_mode = Environment.TONE_MAPPER_AGX
		env.tonemap_exposure = LIVE_EXP
		env.background_energy_multiplier = LIVE_REFL
		sun.light_energy = LIVE_SUN
		for a in OS.get_cmdline_user_args():   # strojenie na komputerze: --sun= --sky= --exp= --refl=
			var kv := a.trim_prefix("--").split("=")
			if kv.size() == 2:
				match kv[0]:
					"sun": sun.light_energy = float(kv[1])
					"sky": env.ambient_light_energy = float(kv[1])
					"exp": env.tonemap_exposure = float(kv[1])
					"refl": env.background_energy_multiplier = float(kv[1])
	# scena 3D z Blendera (v16) albo – gdy jej brak – płaskie kafle Przedpola (trzy okrążenia) i grunt pod nimi
	var laps := range(-1, 2)
	if live:
		laps = []
		k_scroll = BL_K
		var scl: Node3D = load(SCENE_LIVE).instantiate()
		w3.add_child(scl)
		_live_mats(scl, {})
	elif ResourceLoader.exists(SCENE_3D):
		laps = []
		k_scroll = BL_K
		var sc: Node3D = load(SCENE_3D).instantiate()
		w3.add_child(sc)
		_bake_mats(sc, {})
	for lap in laps:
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
	gm.size = Vector2(72.0, 3 * NT * TILE_M + 60.0)
	g.mesh = gm
	var gmat := _tex_mat(ground_tex, Color(0.55, 0.55, 0.55))
	gmat.transparency = BaseMaterial3D.TRANSPARENCY_DISABLED
	gmat.uv1_scale = Vector3(72.0 / 9.0, gm.size.y / TILE_M, 1)
	g.material_override = gmat
	g.position = Vector3(0, -0.3, -gm.size.y / 2 + 30.0 + NT * TILE_M)
	g.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	w3.add_child(g)
	# kamera na „wózku” jadącym razem z przewijaniem
	rig = Node3D.new()
	w3.add_child(rig)
	cam = Camera3D.new()
	cam.keep_aspect = Camera3D.KEEP_WIDTH
	cam.fov = CAM_FOV
	cam.far = 200.0
	cam.position = Vector3(0, CAM_HEIGHT, 0)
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
	if ResourceLoader.exists(SHIP_3D):
		ship_mi = (load(SHIP_3D) as PackedScene).instantiate()
	else:
		var tri := MeshInstance3D.new()
		tri.mesh = st.commit()
		tri.material_override = _flat_mat(Color.WHITE)
		ship_mi = tri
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


# materiały sceny 3D: tekstura z wypalonym światłem; plansza (ST_) przyjmuje cienie na żywo, obiekty DS_ je rzucają
func _bake_mats(n: Node, cache: Dictionary) -> void:
	if n is MeshInstance3D:
		var mi := n as MeshInstance3D
		var ds := mi.name.begins_with("DS_")
		var src := mi.mesh.surface_get_material(0) as BaseMaterial3D
		var tex: Texture2D = src.albedo_texture if src else null
		var key := [tex, ds]
		if not cache.has(key):
			var m := ShaderMaterial.new()
			m.shader = preload("res://baked.gdshader")
			m.set_shader_parameter("tex", tex)
			m.set_shader_parameter("receive", not ds)
			# v0.5: mapa materiału obok tekstury (przedpole_ST_01_mat.png) – połysk i odbicia na żywo
			if tex and not "--nomat" in OS.get_cmdline_user_args():
				var mp := tex.resource_path.get_base_dir() + "/" + tex.resource_path.get_file().get_basename().trim_prefix("przedpole_") + "_mat.png"
				if ResourceLoader.exists(mp):
					m.set_shader_parameter("mat_tex", load(mp))
					m.set_shader_parameter("sky", SKY_TEX)
					m.set_shader_parameter("use_mat", true)
					var np := mp.replace("_mat.png", "_nrm.png")
					if ResourceLoader.exists(np):
						m.set_shader_parameter("nrm_tex", load(np))
						m.set_shader_parameter("use_nrm", true)
			cache[key] = m
		mi.material_override = cache[key]
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if ds else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if ds:
			ds_nodes[String(mi.name)] = mi
	for c in n.get_children():
		_bake_mats(c, cache)


# v0.6: materiały do światła na żywo – kolor z .glb, obok mapa ORM (zacienienie szczelin, chropowatość, metal) i nierówności
func _live_mats(n: Node, cache: Dictionary) -> void:
	if n is MeshInstance3D:
		var mi := n as MeshInstance3D
		var src := mi.mesh.surface_get_material(0) as BaseMaterial3D
		var tex: Texture2D = src.albedo_texture if src else null
		if not cache.has(tex):
			var m := ORMMaterial3D.new()
			m.albedo_texture = tex
			m.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS_ANISOTROPIC
			if tex:
				var base := tex.resource_path.get_base_dir() + "/" + tex.resource_path.get_file().get_basename().trim_prefix("przedpole_")
				if ResourceLoader.exists(base + "_orm.png"):
					m.orm_texture = load(base + "_orm.png")
					m.ao_enabled = true
					m.ao_light_affect = 0.3
				if ResourceLoader.exists(base + "_nrm.png") and not "--nonrm" in OS.get_cmdline_user_args():
					m.normal_enabled = true
					m.normal_texture = load(base + "_nrm.png")
			cache[tex] = m
		mi.material_override = cache[tex]
		mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON
		if mi.name.begins_with("DS_"):
			ds_nodes[String(mi.name)] = mi
	for c in n.get_children():
		_live_mats(c, cache)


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
	rig.position = Vector3(0, 0, -_sz())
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
	overlay.draw_string(font, Vector2(0, vh - 24), VERSION_LIVE if live else VERSION_P,HORIZONTAL_ALIGNMENT_CENTER, W, 22, Color(1, 1, 1, 0.5))
	if over:
		overlay.draw_rect(Rect2(0, 0, W, vh), Color(0, 0, 0, 0.6))
		overlay.draw_string(font, Vector2(0, vh / 2 - 30), "KONIEC GRY", HORIZONTAL_ALIGNMENT_CENTER, W, 72, Color.WHITE)
		overlay.draw_string(font, Vector2(0, vh / 2 + 50), "Wynik: %d – dotknij, by zagrać ponownie" % score, HORIZONTAL_ALIGNMENT_CENTER, W, 34, Color("e8eefc"))
