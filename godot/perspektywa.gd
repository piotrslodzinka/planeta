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
# v0.8: zestrzelony myśliwiec nie znika – koziołkuje, ciągnie dym i ogień, spada na ziemię, wybucha i zostaje
#       wrak z wypaloną plamą, który dymi i odjeżdża razem z mapą.
#       v0.8.2: różne zakończenia (losowo, nie dwa razy z rzędu to samo): rozbicie z wybuchem, ciche spadanie z dymem,
#       wybuch w powietrzu, rozpad na kawałki, korkociąg.
# v0.9: teren w jednym kolorze (granat #26265a): płyty połyskują, obiekty i farba matowe, farba trochę jaśniejsza, bez rdzy i kurzu;
#       własny kolor mają tylko nazwy sekcji i grunt planety (scena z Blendera v19, kolor nakłada baked.gdshader).
# v1.0: błękitny = obiekt do zestrzelenia (kontenery, zbiorniki, cysterny, pojazdy; na razie tylko kolor), pojazdy jeżdżą po drogach,
#       stacje nadawcze z czerwonym światłem zamiast anten, szerszy grunt planety, gładkie płyty ze smugami światła (scena z Blendera v20);
#       nowa jednostka „Taran” (opancerzona, 3 trafienia, podwójny strzał co 2 s; od 4. sekcji parami); myśliwce lecą przodem,
#       rzadsze wybuchy, dym i spalenizna; spadający wrak niszczy błękitny obiekt, na który trafi.

const VERSION_P := "próba perspektywy v1.0"
const EXPL_P := 0.5                   # v1.0: co drugi zestrzelony myśliwiec wybucha (błysk przy trafieniu, ogień przy upadku)
const SMOKE_P := 0.1                  # v1.0: jeden na dziesięć wraków dymi (w locie i na ziemi)
const SCORCH_P := 0.5                 # v1.0: spalenizna na ziemi w połowie upadków
const MODELS := "res://assets/modele/modele.glb"   # v1.0: taran, lazik, czolg (skrypt planeta_modele_v1.py)
const SCENE_JSON := "res://assets/przedpole_mono/przedpole_godot.json"
const BLUE := Color("70c4f3")         # kolor obiektów do zestrzelenia
const BLUE_K := 0.27                  # ich jasność na wypalonym świetle
const SEC_M := 37.8                   # długość sekcji (m gruntu)
const T_AT := [0.3, 0.72]             # „Taran”: w których miejscach sekcji nadlatuje (2 na sekcję)
const T_PAIR_FROM := 4                # od której sekcji lecą dwa obok siebie
const T_HP := 3                       # ile trafień wytrzymuje
const T_SPEED := 165.0                # prędkość lotu w dół (jedn./s)
const T_FIRE := 2.0                   # co ile sekund strzela (para na zmianę, czyli salwa co sekundę)
const T_R := 64.0                     # promień trafienia
const T_SCORE := 300
const VEH_AT := [0.3, 0.75]           # pojazdy: 2 na sekcję
const VEH_LANE := 0.15                # odsunięcie od osi drogi (prawy pas)
const GROUND_Y := 0.22                # wysokość, na której rozbija się wrak (płyty Przedpola: 0,2 m nad gruntem)
const FALL_G := 4.0                   # „grawitacja” spadania (m/s²) – mniej niż prawdziwa, żeby upadek trwał ok. 1,4 s
const FALL_DRAG := 0.7                # wytracanie prędkości poziomej w locie (1/s)
const WRECK_SMOKE := 2.5              # jak długo dymi wrak na ziemi (s)
const MAX_FX := 900                   # najwięcej kłębów dymu/ognia naraz
const DEATH_W := [35, 25, 10, 15, 15]   # szanse zakończeń: rozbicie, dym, wybuch w powietrzu, kawałki, korkociąg

class Wreck:
	var pos := Vector3.ZERO
	var vel := Vector3.ZERO
	var rot := Vector3.ZERO
	var spin := Vector3.ZERO
	var spr: Node3D                    # myśliwiec = Sprite3D, „Taran” = model 3D
	var smoky := false
	var expl := true
	var scorch := true
	var size := 1.0
	var crater: MeshInstance3D
	var landed := false
	var t := 0.0
	var puff := 0.0
	var kind := 0                     # 0 rozbicie, 1 dym, 2 (wybuch – bez wraku), 3 kawałek, 4 korkociąg
	var g := FALL_G
	var cpos := Vector3.ZERO           # korkociąg: środek spirali
	var ang := 0.0

class Taran:                          # v1.0: opancerzona jednostka
	var pos := Vector2.ZERO
	var hp := 3
	var fire := 1.0
	var flash := 0.0
	var puff := 0.0
	var node: Node3D

class Veh:                            # v1.0: pojazd na drodze
	var node: Node3D
	var s0 := 0.0
	var s := 0.0
	var dir := 1.0
	var spd := 0.5
	var dead := false

class Fx:                             # kłąb dymu, ognia albo odłamek
	var pos := Vector3.ZERO
	var vel := Vector3.ZERO
	var t := 0.0
	var life := 1.0
	var s0 := 0.2
	var s1 := 0.6
	var col := Color.WHITE
	var g := 0.0
	var drag := 0.0

const SHIP_3D := "res://assets/mysliwiec/mysliwiec.glb"
const TILE_M := 18.0
const SCENE_3D := "res://assets/przedpole_mono/przedpole.glb"   # v0.9: teren w jednym kolorze (skrypt v19); poprzedni: assets/przedpole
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
var w3d: Node3D
var wrecks: Array[Wreck] = []
var smoke: Array[Fx] = []
var fire: Array[Fx] = []
var mm_smoke: MultiMeshInstance3D
var mm_fire: MultiMeshInstance3D
var crater_mat: StandardMaterial3D
var crater_mesh: PlaneMesh
var last_death := -1
var _fit_h := -1.0
var k_scroll := 1.0                   # 1 = płaskie kafle; BL_K = scena 3D z Blendera
var ds_nodes := {}                    # obiekty do zniszczenia ze sceny 3D: nazwa -> MeshInstance3D
var blue_nodes: Array[MeshInstance3D] = []   # v1.0: obiekty do zestrzelenia
var tarans: Array[Taran] = []
var t_next := 0                       # która „Taran” z kolei w tym okrążeniu
var laps_done := 0
var last_scroll := 0.0
var vehs: Array[Veh] = []
var road: Curve3D
var tx_glow: StandardMaterial3D
var models := {}
var flash_mat: StandardMaterial3D
var char_mat: StandardMaterial3D
var puff_tex: GradientTexture2D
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
	for a in OS.get_cmdline_user_args():   # test: --scroll=N zaczyna dalej na mapie (jednostki, sekcja = 3552)
		if a.begins_with("--scroll="):
			scroll = float(a.substr(9))
			last_scroll = scroll
			while t_next < 8 and (t_next / T_AT.size() + T_AT[t_next % T_AT.size()]) * SEC_M < _center_m():
				t_next += 1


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
	w3d = w3
	_build_fx()
	_build_units()


# v0.8: kłęby dymu (półprzezroczyste) i ognia (świecące, dodawane) jako kwadraty zwrócone do kamery; plama po wraku
func _build_fx() -> void:
	var g := Gradient.new()
	g.set_color(0, Color(1, 1, 1, 1))
	g.set_color(1, Color(1, 1, 1, 0))
	g.add_point(0.45, Color(1, 1, 1, 0.75))
	var puff := GradientTexture2D.new()
	puff.gradient = g
	puff.fill = GradientTexture2D.FILL_RADIAL
	puff.fill_from = Vector2(0.5, 0.5)
	puff.fill_to = Vector2(0.5, 0.0)
	puff.width = 64
	puff.height = 64
	puff_tex = puff
	mm_smoke = _puff_mm(puff, false)
	mm_fire = _puff_mm(puff, true)
	mm_fire.multimesh.mesh.material.render_priority = 1
	var cg := Gradient.new()
	cg.set_color(0, Color(0.05, 0.04, 0.035, 0.9))
	cg.set_color(1, Color(0.05, 0.04, 0.035, 0.0))
	cg.add_point(0.55, Color(0.08, 0.06, 0.05, 0.6))
	var ct := GradientTexture2D.new()
	ct.gradient = cg
	ct.fill = GradientTexture2D.FILL_RADIAL
	ct.fill_from = Vector2(0.5, 0.5)
	ct.fill_to = Vector2(0.5, 0.0)
	crater_mat = StandardMaterial3D.new()
	crater_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	crater_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	crater_mat.albedo_texture = ct
	crater_mesh = PlaneMesh.new()
	crater_mesh.size = Vector2(1.6, 1.6)
	crater_mesh.material = crater_mat


func _puff_mm(tex: Texture2D, add: bool) -> MultiMeshInstance3D:
	var m := StandardMaterial3D.new()
	m.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	m.blend_mode = BaseMaterial3D.BLEND_MODE_ADD if add else BaseMaterial3D.BLEND_MODE_MIX
	m.albedo_texture = tex
	m.vertex_color_use_as_albedo = true
	m.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	m.billboard_keep_scale = true
	var q := QuadMesh.new()
	q.size = Vector2(1, 1)
	q.material = m
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.use_colors = true
	mm.mesh = q
	var mi := MultiMeshInstance3D.new()
	mi.multimesh = mm
	mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	mi.extra_cull_margin = 1000.0
	w3d.add_child(mi)
	return mi


func _add_fx(arr: Array[Fx], pos: Vector3, vel: Vector3, life: float, s0: float, s1: float, col: Color, g := 0.0, drag := 0.0) -> void:
	if smoke.size() + fire.size() >= MAX_FX:
		return
	var p := Fx.new()
	p.pos = pos
	p.vel = vel
	p.life = life
	p.s0 = s0
	p.s1 = s1
	p.col = col
	p.g = g
	p.drag = drag
	arr.append(p)


# zestrzelony myśliwiec: punkty i rozbłysk jak dotąd, ale maszyna nie znika – losowo jedno z kilku zakończeń
func _kill_fighter(f: Fighter) -> void:
	f.out = true
	sq_killed += 1
	score += 100
	var expl := randf() < EXPL_P
	_boom(f.pos, 26 if expl else 7, Color("ff8a1f"), 260.0 if expl else 150.0)
	if w3d == null:
		return
	var kind := last_death
	while kind == last_death:
		var r := randf() * 100.0
		kind = 0
		while r > DEATH_W[kind]:
			r -= DEATH_W[kind]
			kind += 1
	for a in OS.get_cmdline_user_args():   # test: --death=N wymusza jedno zakończenie
		if a.begins_with("--death="):
			kind = int(a.substr(8))
	last_death = kind
	var pos := _world(f.pos, 3.5)
	var v := f.vel.limit_length(900.0)
	var vel := Vector3(v.x / 100.0, 0.6, v.y / 100.0 - SCROLL / 100.0 * k_scroll)
	if "--aim_ds" in OS.get_cmdline_user_args() and blue_nodes.size() > 0:   # test: wrak leci prosto na najbliższy błękitny obiekt
		kind = 0
		var best: MeshInstance3D = null
		for n in blue_nodes:
			if n.visible and (best == null or n.position.distance_to(pos) < best.position.distance_to(pos)):
				best = n
		if best.position.distance_to(pos) < 12.0:
			var tt := 1.5
			var kd := (1.0 - exp(-FALL_DRAG * tt)) / FALL_DRAG
			vel = Vector3((best.position.x - pos.x) / kd, 0.6, (best.position.z - pos.z) / kd)
	var yaw := PI / 2 - f.head
	var dir := -1.0 if randf() < 0.5 else 1.0
	match kind:
		2:
			_air_burst(pos, vel)
		3:
			var hw := f1_tex.get_width() / 2.0
			var hh := f1_tex.get_height() / 2.0
			var ps := F_SIZE / 100.0 / f1_tex.get_width()
			for q in 4:
				var qx := float(q % 2)
				var qz := float(q / 2)
				var w := _new_wreck(3, pos, vel, Vector3(0, yaw, f.roll))
				(w.spr as Sprite3D).region_enabled = true
				(w.spr as Sprite3D).region_rect = Rect2(qx * hw, qz * hh, hw, hh)
				w.smoky = w.smoky and q == 0
				var off := Basis(Vector3.UP, yaw) * Vector3((qx - 0.5) * hw * ps, 0, (qz - 0.5) * hh * ps)
				w.pos += off
				w.vel += off.normalized() * randf_range(1.2, 2.2) + Vector3(0, randf_range(0.3, 1.2), 0)
				w.spin = Vector3(randf_range(-6, 6), randf_range(-8, 8), randf_range(-9, 9))
				w.g = FALL_G * 1.2
			for i in 3:
				_add_fx(fire, pos, Vector3(randf_range(-1, 1), randf_range(0, 1), randf_range(-1, 1)), 0.2, 0.25, 0.45, Color(1.0, 0.6, 0.2, 0.6))
		_:
			var w := _new_wreck(kind, pos, vel, Vector3(0, yaw, f.roll))
			if kind == 1:
				w.spin = Vector3(0.35, dir * randf_range(0.3, 0.8), dir * randf_range(0.5, 1.2))
				w.g = FALL_G * 0.55
			elif kind == 4:
				w.cpos = pos
				w.ang = randf() * TAU
				w.spin = Vector3(0.5, dir * 6.5, dir * 3.0)
				w.g = FALL_G * 0.6
			else:
				w.spin = Vector3(0.9 + randf() * 0.6, dir * (1.5 + randf() * 2.0), dir * (5.0 + randf() * 4.0))
			w.expl = expl
			for i in (2 if expl else 0):
				_add_fx(fire, pos, Vector3(randf_range(-1, 1), randf_range(0, 1), randf_range(-1, 1)), 0.2, 0.25, 0.5, Color(1.0, 0.55, 0.15, 0.6))


func _new_wreck(kind: int, pos: Vector3, vel: Vector3, rot: Vector3) -> Wreck:
	var w := Wreck.new()
	w.kind = kind
	w.pos = pos
	w.vel = vel
	w.rot = rot
	var s := Sprite3D.new()
	s.texture = f1_tex
	s.axis = Vector3.AXIS_Y
	s.pixel_size = F_SIZE / 100.0 / f1_tex.get_width()
	s.shaded = false
	s.double_sided = true
	s.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	s.texture_filter = BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS
	s.position = pos
	s.rotation = rot
	w3d.add_child(s)
	w.spr = s
	w.smoky = randf() < SMOKE_P
	w.scorch = randf() < SCORCH_P
	wrecks.append(w)
	return w


# wybuch w powietrzu: krótka kula ognia, iskry i odłamki, które spadają na ziemię; wraku nie ma
func _air_burst(p: Vector3, vel: Vector3) -> void:
	for i in 5:
		_add_fx(fire, p + Vector3(randf_range(-0.2, 0.2), randf_range(-0.2, 0.2), randf_range(-0.2, 0.2)), vel * 0.3 + Vector3(randf_range(-0.6, 0.6), randf_range(-0.3, 0.6), randf_range(-0.6, 0.6)), randf_range(0.25, 0.4), 0.3, 0.7, Color(1.0, 0.55 + randf() * 0.25, 0.15, 0.65), 0.0, 2.0)
	for i in 16:
		var d := Vector3(randf_range(-1, 1), randf_range(-0.5, 1), randf_range(-1, 1)).normalized() * randf_range(2.0, 5.0)
		_add_fx(fire, p, vel * 0.5 + d, randf_range(0.4, 0.8), 0.09, 0.03, Color(1.0, 0.8, 0.35, 0.9), 6.0, 1.0)
	for i in 10:
		var d := Vector3(randf_range(-1, 1), randf_range(-0.3, 1), randf_range(-1, 1)).normalized() * randf_range(1.0, 3.0)
		_add_fx(smoke, p, vel * 0.5 + d, randf_range(1.0, 1.6), 0.1, 0.07, Color(0.12, 0.1, 0.09, 1.0), 5.0, 0.3)
	for i in 3:
		_add_fx(smoke, p, vel * 0.3 + Vector3(randf_range(-0.3, 0.3), 0.2, randf_range(-0.3, 0.3)), randf_range(0.8, 1.2), 0.3, 0.8, Color(0.22, 0.2, 0.19, 0.35), 0.0, 1.0)


func _scorch(p: Vector3, size: float) -> MeshInstance3D:
	var c := MeshInstance3D.new()
	c.mesh = crater_mesh
	c.position = Vector3(p.x, GROUND_Y + 0.03, p.z)
	c.rotation.y = randf() * TAU
	c.scale = Vector3(size, 1, size)
	c.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	w3d.add_child(c)
	return c


# uderzenie w ziemię – zależnie od zakończenia
func _crash(w: Wreck) -> void:
	w.landed = true
	w.t = 0.0
	w.pos.y = GROUND_Y
	var p := w.pos
	if w.spr is not Sprite3D:
		w.spr.rotation = Vector3(0.12, w.rot.y, 0.16)
		w.spr.position = Vector3(p.x, GROUND_Y + 0.05, p.z)
		_burn(w.spr, 0.75)
		_blast(p, 1.5)
		w.crater = _scorch(p, 1.6)
		return
	w.spr.position = Vector3(p.x, GROUND_Y + 0.06, p.z)
	w.spr.rotation = Vector3(0, w.rot.y, 0)
	(w.spr as Sprite3D).cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	if w.kind == 3:
		w.spr.modulate = Color(0.3, 0.25, 0.22)
		for i in 2:
			_add_fx(smoke, p + Vector3(0, 0.1, 0), Vector3(randf_range(-0.4, 0.4), 0.5, randf_range(-0.4, 0.4)), 0.7, 0.15, 0.4, Color(0.35, 0.32, 0.3, 0.35), 0.0, 1.5)
		return
	if w.kind == 1 or not w.expl:
		w.spr.modulate = Color(0.32, 0.27, 0.25)
		w.spr.scale = Vector3(0.95, 1, 0.85)
		for i in 5:
			var a := randf() * TAU
			_add_fx(smoke, p + Vector3(0, 0.1, 0), Vector3(cos(a) * 1.2, 0.3, sin(a) * 1.2), randf_range(0.8, 1.2), 0.2, 0.6, Color(0.4, 0.37, 0.35, 0.35), 0.0, 2.5)
		if w.scorch:
			w.crater = _scorch(p, 0.55)
		return
	_blast(p, 1.0)
	if w.scorch:
		w.crater = _scorch(p, 1.0)
	w.spr.scale = Vector3(0.95, 1, 0.8)
	w.spr.modulate = Color(0.2, 0.17, 0.15)


# kula ognia, iskry, odłamki i dym na ziemi
func _blast(p: Vector3, k: float) -> void:
	for i in int(4 * k):
		_add_fx(fire, p + Vector3(randf_range(-0.3, 0.3), 0.1, randf_range(-0.3, 0.3)), Vector3(randf_range(-0.8, 0.8), randf_range(0.5, 1.8), randf_range(-0.8, 0.8)), randf_range(0.3, 0.5), 0.3 * k, 0.75 * k, Color(1.0, 0.5 + randf() * 0.25, 0.12, 0.6), 0.0, 2.0)
	for i in int(14 * k):
		var a := randf() * TAU
		var sp := randf_range(2.0, 5.5)
		_add_fx(fire, p, Vector3(cos(a) * sp, randf_range(2.5, 6.0), sin(a) * sp), randf_range(0.5, 1.0), 0.1, 0.04, Color(1.0, 0.8, 0.35, 0.9), 9.0, 0.8)
	for i in int(8 * k):
		var a := randf() * TAU
		var sp := randf_range(1.5, 4.0)
		_add_fx(smoke, p, Vector3(cos(a) * sp, randf_range(3.0, 6.0), sin(a) * sp), randf_range(0.7, 1.2), 0.12, 0.08, Color(0.12, 0.1, 0.09, 1.0), 10.0, 0.5)
	for i in int(3 * k):
		_add_fx(smoke, p + Vector3(randf_range(-0.4, 0.4), 0.3, randf_range(-0.4, 0.4)), Vector3(randf_range(-0.6, 0.6), randf_range(0.6, 1.4), randf_range(-0.6, 0.6)), randf_range(1.0, 1.5), 0.4 * k, 0.9 * k, Color(0.2, 0.18, 0.17, 0.4), 0.0, 1.0)


func _update_wrecks(dt: float) -> void:
	var keep: Array[Wreck] = []
	var gone_z := rig.position.z + near_z + 6.0
	for w in wrecks:
		w.t += dt
		if not w.landed:
			w.vel.y -= w.g * dt
			w.vel.x *= exp(-FALL_DRAG * dt)
			w.vel.z *= exp(-FALL_DRAG * dt)
			w.rot += w.spin * dt
			w.rot.x = min(w.rot.x, 1.1)
			if w.kind == 4:
				w.cpos += w.vel * dt
				w.ang += w.spin.y * dt
				var r: float = min(0.7, w.t * 0.6)
				w.pos = w.cpos + Vector3(cos(w.ang) * r, 0, sin(w.ang) * r)
				w.rot.y = -w.ang
			else:
				w.pos += w.vel * dt
			w.spr.position = w.pos
			w.spr.rotation = w.rot
			if w.spr is Sprite3D:
				w.spr.modulate = Color.WHITE.lerp(Color(0.45, 0.33, 0.28), clamp(w.t / 1.2, 0.0, 1.0))
			w.puff -= dt
			if not w.smoky and w.t > 0.3:     # v1.0: dymi tylko co dziesiąty, reszta ma krótki obłok przy trafieniu
				w.puff = 1.0
			while w.puff <= 0:
				var j := Vector3(randf_range(-0.08, 0.08), randf_range(-0.08, 0.08), randf_range(-0.08, 0.08))
				match w.kind:
					1:
						w.puff += 0.06
						_add_fx(smoke, w.pos + j, Vector3(0, 0.25, 0), randf_range(1.0, 1.4), 0.1, 0.45, Color(0.45, 0.43, 0.42, 0.35), 0.0, 0.0)
					3:
						w.puff += 0.1
						_add_fx(smoke, w.pos + j, Vector3(0, 0.2, 0), randf_range(0.5, 0.7), 0.06, 0.2, Color(0.2, 0.18, 0.18, 0.4), 0.0, 0.0)
					_:
						w.puff += 0.07
						_add_fx(smoke, w.pos + j, Vector3(0, 0.35, 0), randf_range(0.7, 1.0), 0.12, 0.4, Color(0.22, 0.2, 0.2, 0.4), 0.0, 0.0)
						_add_fx(fire, w.pos + j, w.vel * 0.3, 0.15, 0.16, 0.05, Color(1.0, 0.55, 0.15, 0.7))
			var hit := _blue_under(w.pos)
			if hit.size() > 0:
				_crash(w)
				for n in hit:
					_destroy_blue(n)
			elif w.pos.y <= GROUND_Y:
				_crash(w)
		elif w.kind != 3 and w.smoky:
			var dur := WRECK_SMOKE * (0.6 if w.kind == 1 else 1.0)
			var k: float = clamp(1.0 - w.t / dur, 0.0, 1.0)
			w.puff -= dt
			while w.puff <= 0:
				w.puff += 0.25
				var j := Vector3(randf_range(-0.25, 0.25), 0.1, randf_range(-0.25, 0.25))
				if k > 0:
					_add_fx(smoke, w.pos + j, Vector3(0.15, 0.7 + k * 0.5, 0.0), randf_range(1.0, 1.4), 0.15, 0.4 + k * 0.3, Color(0.17, 0.16, 0.16, 0.3 * k + 0.05), 0.0, 0.0)
				if k > 0.6 and w.kind != 1:
					_add_fx(fire, w.pos + j, Vector3(0, 0.6, 0), 0.3, 0.15 * k, 0.05, Color(1.0, 0.5, 0.12, 0.6))
		if w.pos.z > gone_z:
			w.spr.queue_free()
			if w.crater:
				w.crater.queue_free()
		else:
			keep.append(w)
	wrecks = keep
	_step_fx(smoke, mm_smoke.multimesh, dt)
	_step_fx(fire, mm_fire.multimesh, dt)


func _step_fx(arr: Array[Fx], mm: MultiMesh, dt: float) -> void:
	var i := 0
	while i < arr.size():
		var p := arr[i]
		p.t += dt
		if p.t >= p.life:
			arr[i] = arr[arr.size() - 1]
			arr.pop_back()
			continue
		p.vel.y -= p.g * dt
		p.vel *= exp(-p.drag * dt)
		p.pos += p.vel * dt
		if p.g > 0 and p.pos.y < GROUND_Y:
			p.pos.y = GROUND_Y
			p.vel = Vector3.ZERO
		i += 1
	mm.instance_count = arr.size()
	for j in arr.size():
		var p := arr[j]
		var u := p.t / p.life
		var s := lerpf(p.s0, p.s1, sqrt(u))
		mm.set_instance_transform(j, Transform3D(Basis().scaled(Vector3(s, s, s)), p.pos))
		var c := p.col
		c.a *= 1.0 - u * u
		mm.set_instance_color(j, c)


# materiały sceny 3D: tekstura z wypalonym światłem; plansza (ST_) przyjmuje cienie na żywo, obiekty DS_ je rzucają
func _bake_mats(n: Node, cache: Dictionary) -> void:
	if n is MeshInstance3D:
		var mi := n as MeshInstance3D
		var ds := mi.name.begins_with("DS_")
		var src := mi.mesh.surface_get_material(0) as BaseMaterial3D
		var tex: Texture2D = src.albedo_texture if src else null
		var blue := mi.name.begins_with("DS_cont_") or mi.name.begins_with("DS_tank_") or mi.name.begins_with("DS_fueltruck_")
		var key := [tex, ds, blue]
		if not cache.has(key):
			var m := ShaderMaterial.new()
			m.shader = preload("res://baked.gdshader")
			m.set_shader_parameter("tex", tex)
			m.set_shader_parameter("receive", not ds)
			m.set_shader_parameter("mono", SCENE_3D.contains("przedpole_mono"))
			m.set_shader_parameter("own", mi.name.begins_with("GR_"))   # v1.0: grunt planety – własny kolor
			if blue:
				m.set_shader_parameter("plate_col", BLUE)
				m.set_shader_parameter("mono_k", BLUE_K)
				m.set_shader_parameter("paint_k", 1.0)
			for a in OS.get_cmdline_user_args():   # strojenie na komputerze, np. --mono_k=0.8 --gloss_k=1.5
				var kv := a.trim_prefix("--").split("=")
				if kv.size() == 2 and kv[0] in ["mono_k", "paint_k", "planet_k", "gloss_k", "gloss_tint", "plate_rough", "bump_k", "streak_k"] and not (blue and kv[0] in ["mono_k", "paint_k"]):
					m.set_shader_parameter(kv[0], float(kv[1]))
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
			if blue:
				blue_nodes.append(mi)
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
		s.rotation = Vector3(0, PI / 2 - f.head, 0)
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
	_update_units(min(dt, 0.05))
	_update_wrecks(min(dt, 0.05))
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


# ---------- v1.0: „Taran”, pojazdy, stacje nadawcze, niszczenie błękitnych obiektów ----------
func _build_units() -> void:
	flash_mat = StandardMaterial3D.new()
	flash_mat.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	flash_mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	flash_mat.albedo_color = Color(1, 1, 1, 0.65)
	char_mat = flash_mat.duplicate()
	char_mat.albedo_color = Color(0.03, 0.025, 0.025, 0.75)
	if ResourceLoader.exists(MODELS):
		var sc: Node = load(MODELS).instantiate()
		for c in sc.get_children():
			models[String(c.name)] = c
			sc.remove_child(c)
		sc.free()
	if not ResourceLoader.exists(SCENE_JSON):
		return
	var d: Dictionary = (load(SCENE_JSON) as JSON).data
	_build_lights(d.get("transmitters", []))
	_build_road(d.get("road", []))


# czerwone światła ostrzegawcze na szczytach stacji nadawczych
func _build_lights(tx: Array) -> void:
	var red := StandardMaterial3D.new()
	red.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	red.albedo_color = Color(1.0, 0.12, 0.06)
	var bulb := SphereMesh.new()
	bulb.radius = 0.055
	bulb.height = 0.11
	bulb.radial_segments = 12
	bulb.rings = 6
	bulb.material = red
	tx_glow = StandardMaterial3D.new()
	tx_glow.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	tx_glow.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	tx_glow.blend_mode = BaseMaterial3D.BLEND_MODE_ADD
	tx_glow.billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	tx_glow.albedo_texture = puff_tex
	var q := QuadMesh.new()
	q.size = Vector2(0.6, 0.6)
	q.material = tx_glow
	for t in tx:
		for m in [bulb, q]:
			var mi := MeshInstance3D.new()
			mi.mesh = m
			mi.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			mi.position = Vector3(t[0], t[1], t[2])
			w3d.add_child(mi)


# oś drogi głównej z zaokrąglonymi zakrętami i pojazdy rozstawione po 2 na sekcję
func _build_road(pts: Array) -> void:
	if pts.size() < 2 or not models.has("czolg"):
		return
	road = Curve3D.new()
	road.bake_interval = 0.1
	var v := pts.map(func(p): return Vector3(p[0], p[1] + 0.01, p[2]))
	road.add_point(v[0])
	for i in range(1, v.size() - 1):
		var a: Vector3 = (v[i - 1] - v[i]).normalized() * 0.3
		var b: Vector3 = (v[i + 1] - v[i]).normalized() * 0.3
		if a.dot(b) < -0.08:              # prosto
			road.add_point(v[i])
		else:
			road.add_point(v[i] + a, Vector3.ZERO, -a * 0.55)
			road.add_point(v[i] + b, -b * 0.55, Vector3.ZERO)
	road.add_point(v[-1])
	for k in 4:
		for i in VEH_AT.size():
			var z: float = -(k + VEH_AT[i]) * SEC_M
			var ve := Veh.new()
			ve.node = (models["czolg" if (k + i) % 2 == 0 else "lazik"] as Node3D).duplicate()
			ve.s0 = road.get_closest_offset(Vector3(0, 0.2, z))
			ve.dir = 1.0 if i == 1 else -1.0
			ve.spd = 0.3 if (k + i) % 2 == 0 else 0.5
			w3d.add_child(ve.node)
			vehs.append(ve)
	_reset_lap()


func _reset_lap() -> void:
	t_next = 0
	for ve in vehs:
		ve.s = ve.s0
		ve.dead = false
	for n in blue_nodes:
		n.visible = true


func _restart() -> void:
	super._restart()
	laps_done = 0
	last_scroll = 0.0
	for t in tarans:
		t.node.queue_free()
	tarans.clear()
	_reset_lap()


func _exit_tree() -> void:
	for m in models.values():
		m.free()


# numer sekcji, nad którą jest środek ekranu (liczony dalej po zapętleniu mapy), i miejsce w okrążeniu
func _center_m() -> float:
	return (scroll + H * 0.5) / 100.0 * k_scroll


func _update_units(dt: float) -> void:
	if scroll < last_scroll:              # mapa wróciła na początek
		laps_done += 1
		_reset_lap()
	last_scroll = scroll
	if tx_glow:
		tx_glow.albedo_color = Color(1.0, 0.1, 0.05, 0.35 + 0.65 * pow(0.5 + 0.5 * sin(game_t * 3.2), 2.0))
	var top_z := rig.position.z - 24.0
	var bot_z := rig.position.z + near_z + 2.0
	for ve in vehs:
		if not ve.dead and ve.node.position.z > top_z - 2.0 and not over:
			ve.s = clampf(ve.s + ve.dir * ve.spd * dt, 0.3, road.get_baked_length() - 0.3)
		var p := road.sample_baked(ve.s)
		var f := (road.sample_baked(ve.s + 0.12) - road.sample_baked(ve.s - 0.12)).normalized() * ve.dir
		ve.node.position = p + Vector3(-f.z, 0, f.x) * VEH_LANE
		ve.node.rotation.y = atan2(-f.x, -f.z)
		ve.node.visible = not ve.dead and ve.node.position.z < bot_z and ve.node.position.z > top_z - 4.0
	if over:
		return
	if t_next < 4 * T_AT.size() and models.has("taran"):
		var k := t_next / T_AT.size()
		var at: float = min((k + T_AT[t_next % T_AT.size()]) * SEC_M, (TOTAL_H - H * 0.5) / 100.0 * k_scroll - 2.0)
		if _center_m() >= at:
			t_next += 1
			_spawn_taran(laps_done * 4 + k + 1 >= T_PAIR_FROM or "--pair" in OS.get_cmdline_user_args())
	var keep: Array[Taran] = []
	for t in tarans:
		t.pos.y += T_SPEED * dt
		t.flash -= dt
		t.fire -= dt
		if t.fire <= 0.0:
			t.fire += T_FIRE
			if t.pos.y > 20.0 and t.pos.y < H - 150.0:
				for sx in [-48.0, 48.0]:      # dwa działka na skrzydłach
					var e := EShot.new()
					e.pos = t.pos + Vector2(sx, 56)
					e.vel = Vector2(0, 520)
					eshots.append(e)
					_add_fx(fire, _world(e.pos, 3.53), Vector3(0, 0, 1.0), 0.12, 0.2, 0.1, Color(1.0, 0.8, 0.3, 0.9))
		if alive and inv <= 0 and t.pos.distance_to(ship) < T_R + 18.0:
			_kill_ship()
			_hit_taran(t)
		if t.hp <= 0:
			_kill_taran(t)
			continue
		if t.pos.y > H + 120.0:
			t.node.queue_free()
			continue
		t.node.position = _world(t.pos, 3.5)
		_overlay(t.node, flash_mat if t.flash > 0 else null)
		t.puff -= dt
		if t.hp == 1 and t.puff <= 0:         # ostatnie trafienie przed zniszczeniem – dymi
			t.puff = 0.07
			_add_fx(smoke, t.node.position + Vector3(0.15, 0.1, -0.2), Vector3(0, 0.3, -0.4), 0.8, 0.12, 0.4, Color(0.2, 0.18, 0.18, 0.5))
		keep.append(t)
	tarans = keep


func _spawn_taran(pair: bool) -> void:
	var x := randf_range(220.0, W - 220.0) if pair else randf_range(130.0, W - 130.0)
	for i in (2 if pair else 1):
		var t := Taran.new()
		t.hp = T_HP
		t.pos = Vector2(x + ((i * 2 - 1) * 92.0 if pair else 0.0), -110.0)
		t.fire = 1.1 + i * T_FIRE / 2.0
		t.node = (models["taran"] as Node3D).duplicate()
		t.node.rotation.y = PI
		t.node.position = _world(t.pos, 3.5)
		w3d.add_child(t.node)
		tarans.append(t)


func _overlay(n: Node, m: Material) -> void:
	if n is GeometryInstance3D:
		n.material_overlay = m
	for c in n.get_children():
		_overlay(c, m)


func _burn(n: Node3D, a: float) -> void:
	char_mat.albedo_color.a = a
	_overlay(n, char_mat)


func _hit_taran(t: Taran) -> void:
	t.hp -= 1
	t.flash = 0.07
	_boom(t.pos + Vector2(0, 30), 5, Color("ffd27a"), 160.0)


func _kill_taran(t: Taran) -> void:
	score += T_SCORE
	_boom(t.pos, 40, Color("ff8a1f"), 320.0)
	var p := _world(t.pos, 3.5)
	var vel := Vector3(0, 0.4, T_SPEED / 100.0 - SCROLL / 100.0 * k_scroll)
	_air_burst(p, vel)
	var w := Wreck.new()
	w.kind = 0
	w.pos = p
	w.vel = vel
	w.rot = Vector3(0, PI, 0)
	w.spin = Vector3(0.35, randf_range(-0.8, 0.8), (1.0 if randf() < 0.5 else -1.0) * randf_range(1.0, 2.0))
	w.smoky = true
	w.spr = t.node
	_overlay(t.node, null)
	wrecks.append(w)


func _update_shots(dt: float) -> void:
	if tarans.size() > 0:
		var keep: Array[Vector2] = []
		for s in shots:
			var hit := false
			for t in tarans:
				if t.hp > 0 and t.pos.y > -40.0 and (s + Vector2(0, -750.0 * dt)).distance_to(t.pos) < T_R:
					_hit_taran(t)
					hit = true
					break
			if not hit:
				keep.append(s)
		shots = keep
	super._update_shots(dt)


# błękitne obiekty (i pojazdy), w które właśnie uderza spadający wrak
func _blue_under(p: Vector3) -> Array:
	var r := []
	if p.y > 1.8:
		return r
	for n in blue_nodes:
		if not n.visible or absf(n.position.z - p.z) > 2.5:
			continue
		var b := n.get_aabb()
		b.position += n.position
		if p.y <= b.end.y + 0.05 and p.x > b.position.x - 0.25 and p.x < b.end.x + 0.25 and p.z > b.position.z - 0.25 and p.z < b.end.z + 0.25:
			r.append(n)
	for ve in vehs:
		if not ve.dead and ve.node.visible and p.y < 0.45 and Vector2(ve.node.position.x - p.x, ve.node.position.z - p.z).length() < 0.5:
			r.append(ve)
	# kontenery w tym samym stosie giną razem
	if r.size() > 0 and r[0] is MeshInstance3D:
		for n in blue_nodes:
			if n.visible and not n in r and Vector2(n.position.x - r[0].position.x, n.position.z - r[0].position.z).length() < 0.25:
				r.append(n)
	return r


func _destroy_blue(o) -> void:
	var p: Vector3
	if o is Veh:
		o.dead = true
		p = o.node.position
	else:
		o.visible = false
		p = o.position
	print("PLANETA: wrak zniszczył obiekt ", "pojazd" if o is Veh else o.name)
	_blast(Vector3(p.x, GROUND_Y, p.z), 1.4)
	for i in 8:                            # błękitne odłamki
		var a := randf() * TAU
		_add_fx(smoke, p + Vector3(0, 0.2, 0), Vector3(cos(a) * randf_range(1.0, 3.0), randf_range(2.5, 5.0), sin(a) * randf_range(1.0, 3.0)), randf_range(0.8, 1.3), 0.12, 0.09, BLUE, 9.0, 0.5)
	var w := Wreck.new()                   # ciemna plama, która odjeżdża z mapą
	w.landed = true
	w.kind = 3
	w.pos = p
	w.spr = Node3D.new()
	w3d.add_child(w.spr)
	w.crater = _scorch(p, 0.9)
	wrecks.append(w)
