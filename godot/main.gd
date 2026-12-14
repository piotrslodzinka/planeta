extends Node2D
# PLANETA – próba w Godot 4 (v0.1): przewijane Przedpole z kafli, statek gracza, eskadra myśliwców,
# cień statków liczony w shaderze z map wysokości. Liczby jak w wersji HTML v0.1.0 (1 m = 100 jednostek, ekran 900 szer.).

const VERSION := "próba Godot v0.1"
const W := 900.0
const TILE_H := 1800.0
const NT := 8
const TOTAL_H := TILE_H * NT
const SCROLL := 70.0 * 0.9396926        # 70·cos 20° jednostek/s – sekcja 54 s
const GROUND_K := 0.93                   # paralaksa gruntu
const HAZE_K := 1.55                     # paralaksa dymu
const HAZE_A := 0.7
const PLATE_SH := Vector2(26, 32)        # cień płyt na gruncie
const SHIP_COL := Color("3fd0ff")
const F_SIZE := 94.0                     # myśliwiec na ekranie
const TIERS := [
	{"n": 6, "dive": 1.4, "rolls": 0, "shot": 4.0, "aim": false, "spd": 0.95},
	{"n": 8, "dive": 1.8, "rolls": 1, "shot": 2.5, "aim": false, "spd": 1.0},
	{"n": 10, "dive": 1.5, "rolls": 2, "shot": 1.5, "aim": true, "spd": 1.0}]
const ENTRY_X := [150.0, 450.0, 750.0]

class Fighter:
	var pos := Vector2.ZERO
	var prev := Vector2.ZERO
	var form := Vector2.ZERO
	var st := "enter"
	var t := 0.0
	var p0 := Vector2.ZERO
	var p1 := Vector2.ZERO
	var p2 := Vector2.ZERO
	var p3 := Vector2.ZERO
	var head := PI / 2
	var roll := 0.0
	var shot := false
	var out := false
	var vel := Vector2.ZERO          # prędkość na ekranie (jedn./s) – perspektywa: lot zestrzelonego myśliwca

class Part:
	var pos := Vector2.ZERO
	var vel := Vector2.ZERO
	var t := 0.0
	var col := Color.WHITE

class EShot:
	var pos := Vector2.ZERO
	var vel := Vector2.ZERO

var tiles: Array[Texture2D] = []
var ground_tex: Texture2D
var f1_tex: Texture2D
var haze_tex: GradientTexture2D
var haze := []
var font: Font

var L_ground: Node2D
var L_plsh: Node2D
var L_plates: Node2D
var obj_sh: ColorRect
var L_haze: Node2D
var L_act: Node2D
var hud: Label

var H := 1600.0
var scroll := 0.0
var skip_2d := false               # perspektywa ze sceną 3D: płaskie kafle i mapy wysokości niepotrzebne (mniejszy APK)
var game_t := 0.0
var score := 0
var lives := 3
var over := false

var ship := Vector2(450, 1340)
var target := Vector2(450, 1340)
var ship_vx := 0.0
var shot_cd := 0.0
var inv := 2.0
var alive := true
var respawn := 0.0
var dragging := false
var drag_off := Vector2.ZERO

var shots: Array[Vector2] = []
var eshots: Array[EShot] = []
var parts: Array[Part] = []
var floats := []
var fl: Array[Fighter] = []
var tier := 1
var sq_n := 0
var sq_killed := 0
var sq_done := true
var sq_next := 2.0
var sq_count := 0
var dive_t := 2.5
var fshot_t := 4.0


func _ready() -> void:
	if scene_file_path == "res://main.tscn" and (OS.has_feature("perspektywa") or "--persp" in OS.get_cmdline_user_args()):
		get_tree().change_scene_to_file.call_deferred("res://perspektywa.tscn")   # próba perspektywy (osobny APK)
		return
	for i in NT:
		if not skip_2d:
			tiles.append(load("res://assets/pp%02d.webp" % (i + 1)))
	ground_tex = load("res://assets/ppg.webp")
	f1_tex = load("res://assets/f1.png")
	font = ThemeDB.fallback_font
	L_ground = _layer(_draw_ground)
	L_plsh = _layer(_draw_plate_shadow)
	var pm := ShaderMaterial.new()
	pm.shader = load("res://plate_shadow.gdshader")
	L_plsh.material = pm
	L_plates = _layer(_draw_plates)
	obj_sh = ColorRect.new()
	obj_sh.mouse_filter = Control.MOUSE_FILTER_IGNORE
	var om := ShaderMaterial.new()
	om.shader = load("res://obj_shadow.gdshader")
	if not skip_2d:
		om.set_shader_parameter("hmap", _build_heightmap())
	obj_sh.material = om
	add_child(obj_sh)
	L_haze = _layer(_draw_haze)
	L_haze.modulate = Color(1, 1, 1, HAZE_A)
	L_act = _layer(_draw_actors)
	om.set_shader_parameter("ftex", f1_tex)
	om.set_shader_parameter("f_size", F_SIZE)
	_build_haze()
	var cl := CanvasLayer.new()
	add_child(cl)
	hud = Label.new()
	hud.position = Vector2(24, 18)
	var ls := LabelSettings.new()
	ls.font_size = 34
	ls.outline_size = 8
	ls.outline_color = Color(0, 0, 0, 0.8)
	hud.label_settings = ls
	cl.add_child(hud)
	_resize()


func _layer(cb: Callable) -> Node2D:
	var n := Node2D.new()
	add_child(n)
	n.draw.connect(cb.bind(n))
	return n


# 8 map wysokości (pph01–08) sklejone w jedną teksturę: kafel 1 na dole, kafel 8 na górze
func _build_heightmap() -> ImageTexture:
	var first: Image = (load("res://assets/pph01.png") as Texture2D).get_image()
	var w := first.get_width()
	var h := first.get_height()
	var comb := Image.create(w, h * NT, false, Image.FORMAT_L8)
	for i in NT:
		var im: Image = (load("res://assets/pph%02d.png" % (i + 1)) as Texture2D).get_image()
		if im.is_compressed():
			im.decompress()
		im.convert(Image.FORMAT_L8)
		if im.get_width() != w or im.get_height() != h:
			im.resize(w, h)
		comb.blit_rect(im, Rect2i(0, 0, w, h), Vector2i(0, (NT - 1 - i) * h))
	return ImageTexture.create_from_image(comb)


func _build_haze() -> void:
	haze_tex = GradientTexture2D.new()
	haze_tex.fill = GradientTexture2D.FILL_RADIAL
	haze_tex.fill_from = Vector2(0.5, 0.5)
	haze_tex.fill_to = Vector2(1.0, 0.5)
	haze_tex.width = 128
	haze_tex.height = 128
	var g := Gradient.new()
	g.set_color(0, Color(1, 1, 1, 1))
	g.set_color(1, Color(1, 1, 1, 0))
	haze_tex.gradient = g
	var rng := RandomNumberGenerator.new()
	rng.seed = 7
	for k in 46:
		var a := 0.05 + rng.randf() * 0.13
		var dark := rng.randf() < 0.6
		var col := Color8(40, 34, 36) if dark else Color8(200, 195, 190)
		col.a = a * 1.6 if dark else a
		haze.append([Vector2(rng.randf() * 900.0, rng.randf() * 1800.0), (40.0 + rng.randf() * 130.0) * 2.0, col])


func _resize() -> void:
	H = get_viewport_rect().size.y
	obj_sh.position = Vector2.ZERO
	obj_sh.size = Vector2(W, H)
	var m: ShaderMaterial = obj_sh.material
	m.set_shader_parameter("view_h", H)
	m.set_shader_parameter("total_h", TOTAL_H)


func _restart() -> void:
	scroll = 0.0
	score = 0
	lives = 3
	over = false
	alive = true
	inv = 2.0
	ship = Vector2(W / 2, H - 260)
	target = ship
	shots.clear(); eshots.clear(); parts.clear(); fl.clear(); floats.clear()
	tier = 1; sq_done = true; sq_next = 2.0; sq_count = 0


# ---------- sterowanie: palec – przeciąganie (statek z przesunięciem), mysz – statek za kursorem, klawisze – strzałki/WASD ----------
func _to_logic(p: Vector2) -> Vector2:   # punkt ekranu -> współrzędne gry (w perspektywie nadpisane)
	return p


func _input(e: InputEvent) -> void:
	e = make_input_local(e)
	if e is InputEventMouseButton and e.button_index == MOUSE_BUTTON_LEFT:
		if e.pressed:
			if over:
				_restart()
				return
			dragging = true
			drag_off = ship - _to_logic(e.position)
		else:
			dragging = false
	elif e is InputEventMouseMotion:
		if dragging:
			target = _to_logic(e.position) + drag_off
		elif not DisplayServer.is_touchscreen_available():
			target = _to_logic(e.position)
	elif e is InputEventKey and e.pressed and over and e.keycode in [KEY_ENTER, KEY_SPACE]:
		_restart()


func _process(dt: float) -> void:
	dt = min(dt, 0.05)
	if abs(get_viewport_rect().size.y - H) > 0.5:
		_resize()
	if not over:
		game_t += dt
		scroll += SCROLL * dt
		if scroll > TOTAL_H - H:
			scroll = 0.0   # próba: Przedpole zapętlone
		_update_ship(dt)
		_update_squad(dt)
		_update_shots(dt)
	for p in parts:
		p.pos += p.vel * dt
		p.vel *= 0.96
		p.t -= dt
	parts = parts.filter(func(p): return p.t > 0)
	for f in floats:
		f[2] += dt
		f[0].y -= 40 * dt
	floats = floats.filter(func(f): return f[2] < 1.6)
	_update_shadow_params()
	for n in [L_ground, L_plsh, L_plates, L_haze, L_act]:
		n.queue_redraw()
	hud.text = "WYNIK %d    STATKI %d    FPS %d" % [score, lives, Engine.get_frames_per_second()]
	_test_shots()


# test: godot --path . -- --shot=<folder>  → zrzuty ekranu w kilku chwilach gry, potem wyjście
var _shot_dir := ""
var _shot_i := 0
var SHOT_TIMES := [3.0, 6.0, 9.0, 14.0]   # --times=a,b,c zmienia chwile zrzutów
func _test_shots() -> void:
	if _shot_dir == "":
		for a in OS.get_cmdline_user_args():
			if a.begins_with("--shot="):
				_shot_dir = a.substr(7)
				inv = 999.0
			if a.begins_with("--times="):
				SHOT_TIMES = Array(a.substr(8).split(",")).map(func(x): return float(x))
		if _shot_dir == "":
			_shot_dir = "-"
	if _shot_dir == "-" or _shot_i >= SHOT_TIMES.size():
		return
	if game_t >= SHOT_TIMES[_shot_i]:
		get_viewport().get_texture().get_image().save_png("%s/shot_%d.png" % [_shot_dir, _shot_i])
		print("shot ", _shot_i, " scroll=", scroll, " fighters=", fl.size(), " fps=", Engine.get_frames_per_second())
		_shot_i += 1
		if _shot_i >= SHOT_TIMES.size():
			get_tree().quit()


func _update_ship(dt: float) -> void:
	if alive:
		var k := Vector2(
			float(Input.is_key_pressed(KEY_RIGHT) or Input.is_key_pressed(KEY_D)) - float(Input.is_key_pressed(KEY_LEFT) or Input.is_key_pressed(KEY_A)),
			float(Input.is_key_pressed(KEY_DOWN) or Input.is_key_pressed(KEY_S)) - float(Input.is_key_pressed(KEY_UP) or Input.is_key_pressed(KEY_W)))
		target += k * 700.0 * dt
		target = Vector2(clamp(target.x, 40, W - 40), clamp(target.y, 80, H - 60))
		var old := ship.x
		ship += (target - ship) * min(1.0, dt * 14.0)
		ship_vx = lerp(ship_vx, (ship.x - old) / max(dt, 0.001), min(1.0, dt * 10.0))
		inv = max(0.0, inv - dt)
		shot_cd -= dt
		if shot_cd <= 0:
			shot_cd = 0.16
			shots.append(ship + Vector2(0, -40))
	else:
		respawn -= dt
		if respawn <= 0:
			if lives <= 0:
				over = true
				return
			alive = true
			inv = 2.5
			ship = Vector2(W / 2, H - 260)
			target = ship


func _kill_ship() -> void:
	if not alive or inv > 0:
		return
	alive = false
	lives -= 1
	respawn = 1.5
	_boom(ship, 40, SHIP_COL, 320)


func _boom(at: Vector2, n: int, col: Color, sp := 260.0) -> void:
	for i in n:
		var p := Part.new()
		var a := randf() * TAU
		p.pos = at
		p.vel = Vector2(cos(a), sin(a)) * sp * (0.3 + randf())
		p.t = 0.5 + randf() * 0.5
		p.col = col
		parts.append(p)


# ---------- eskadra: wlot łukiem do szyku, kołysanie, nurkowania na gracza, strzały w dół ----------
func _spawn_squad() -> void:
	var T: Dictionary = TIERS[tier - 1]
	sq_n = T.n
	sq_killed = 0
	sq_done = false
	dive_t = 2.5
	fshot_t = T.shot
	var cols := sq_n / 2
	var ex: float = ENTRY_X[sq_count % 3]
	sq_count += 1
	for i in sq_n:
		var f := Fighter.new()
		var r := i / cols
		var c := i % cols
		f.form = Vector2(W / 2 - (cols - 1) * 110.0 / 2 + c * 110.0, 230.0 + r * 95.0)
		f.p0 = Vector2(ex, -60)
		f.p1 = Vector2(ex + (f.form.x - ex) * 0.3, H * 0.55)
		f.t = -i * 0.16
		f.pos = f.p0
		f.prev = f.pos
		fl.append(f)


func _update_squad(dt: float) -> void:
	if sq_done:
		sq_next -= dt
		if sq_next <= 0:
			_spawn_squad()
		return
	var T: Dictionary = TIERS[tier - 1]
	var spd: float = T.spd
	var sway := Vector2(sin(game_t * 0.8) * 40.0, 0)
	var forms := fl.filter(func(f): return f.st == "form")
	dive_t -= dt
	if dive_t <= 0 and forms.size() > 0 and alive:
		dive_t = T.dive
		var f: Fighter = forms.pick_random()
		var s := -1.0 if f.pos.x > ship.x else 1.0
		f.st = "dive"
		f.t = 0
		f.shot = false
		f.p0 = f.pos
		f.p1 = f.pos + Vector2(-s * 140, 200)
		f.p2 = Vector2(ship.x, ship.y - 220)
		f.p3 = Vector2(ship.x + s * 180, H + 100)
	fshot_t -= dt
	if fshot_t <= 0 and forms.size() > 0 and alive:
		fshot_t = T.shot
		_enemy_fire(forms.pick_random().pos, T.aim)
	for f in fl:
		if f.out:
			continue
		f.t += dt * spd
		match f.st:
			"enter":
				var u: float = clamp(f.t / 1.7, 0.0, 1.0)
				if f.t >= 0:
					f.pos = f.p0.lerp(f.p1, u).lerp(f.p1.lerp(f.form + sway, u), u)
				if u >= 1.0:
					f.st = "form"
			"form":
				f.pos = f.pos.lerp(f.form + sway, min(1.0, dt * 6.0))
			"dive":
				var u: float = clamp(f.t / 2.4, 0.0, 1.0)
				f.pos = f.p0.bezier_interpolate(f.p1, f.p2, f.p3, u)
				f.roll = TAU * float(T.rolls) * clamp(f.t / 1.0, 0.0, 1.0)
				if not f.shot and u > 0.35:
					f.shot = true
					_enemy_fire(f.pos, true)
				if u >= 1.0:
					f.st = "back"
					f.t = 0
					f.roll = 0
					f.p0 = Vector2(f.pos.x, -80)
					f.pos = f.p0
					f.prev = f.pos
			"back":
				var u: float = clamp(f.t / 1.8, 0.0, 1.0)
				var c := Vector2(f.p0.x, f.form.y - 300)
				f.pos = f.p0.lerp(c, u).lerp(c.lerp(f.form + sway, u), u)
				if u >= 1.0:
					f.st = "form"
		var mv := f.pos - f.prev
		f.prev = f.pos
		f.vel = mv / max(dt, 0.001)
		var want := PI / 2 if (f.st == "form" or mv.length() < 0.3) else mv.angle()
		f.head = lerp_angle(f.head, want, min(1.0, dt * 8.0))
		if alive and f.t >= 0 and f.pos.distance_to(ship) < 45:
			_kill_fighter(f)
			_kill_ship()
	if fl.all(func(f): return f.out):
		if sq_killed == sq_n:
			var b := 50 * sq_n
			score += b
			floats.append([Vector2(W / 2, 400), "BONUS +%d" % b, 0.0])
		fl.clear()
		sq_done = true
		sq_next = 2.5
		tier = tier % 3 + 1


func _enemy_fire(from: Vector2, aim: bool) -> void:
	var e := EShot.new()
	e.pos = from + Vector2(0, 20)
	e.vel = (ship - from).normalized() * 500.0 if aim else Vector2(0, 480)
	eshots.append(e)


func _kill_fighter(f: Fighter) -> void:
	f.out = true
	sq_killed += 1
	score += 100
	_boom(f.pos, 26, Color("ff8a1f"))


func _update_shots(dt: float) -> void:
	var keep: Array[Vector2] = []
	for s in shots:
		var p := s + Vector2(0, -1500 * dt)
		var hit := false
		for f in fl:
			if not f.out and f.t >= 0 and p.distance_to(f.pos) < 40:
				_kill_fighter(f)
				hit = true
				break
		if not hit and p.y > -30:
			keep.append(p)
	shots = keep
	for e in eshots:
		e.pos += e.vel * dt
		if alive and e.pos.distance_to(ship) < 24:
			e.vel = Vector2.ZERO
			e.pos.y = -999
			_kill_ship()
	eshots = eshots.filter(func(e): return e.pos.y > -50 and e.pos.y < H + 50 and e.pos.x > -50 and e.pos.x < W + 50)


# ---------- rysowanie ----------
func _tile_yb(i: int) -> float:
	return H - (i * TILE_H - scroll)


func _draw_ground(n: Node2D) -> void:
	var g := scroll * GROUND_K
	var dim := Color(0.7, 0.7, 0.7)
	for j in range(floori(g / TILE_H), floori((g + H) / TILE_H) + 1):
		var y0 := H - ((j + 1) * TILE_H - g)
		if j % 2 == 1:
			n.draw_set_transform(Vector2(0, y0 + TILE_H), 0, Vector2(1, -1))
			n.draw_texture_rect(ground_tex, Rect2(0, 0, W, TILE_H + 1), false, dim)
		else:
			n.draw_set_transform(Vector2.ZERO)
			n.draw_texture_rect(ground_tex, Rect2(0, y0, W, TILE_H + 1), false, dim)
	n.draw_set_transform(Vector2.ZERO)


func _draw_plate_shadow(n: Node2D) -> void:
	for i in NT:
		var yb := _tile_yb(i)
		if yb + PLATE_SH.y < -20 or yb - TILE_H > H + 20:
			continue
		n.draw_texture_rect(tiles[i], Rect2(PLATE_SH.x, yb - TILE_H + PLATE_SH.y, W, TILE_H), false)


func _draw_plates(n: Node2D) -> void:
	for i in NT:
		var yb := _tile_yb(i)
		if yb < -20 or yb - TILE_H > H + 20:
			continue
		n.draw_texture_rect(tiles[i], Rect2(0, yb - TILE_H - 1, W, TILE_H + 2), false)
	n.draw_rect(Rect2(0, 0, W, H), Color(0, 0, 0, 0.15))


func _draw_haze(n: Node2D) -> void:
	var off := fmod(scroll * HAZE_K, TILE_H)
	var dx := fmod(game_t * 6.0, W)
	for b in haze:
		var p: Vector2 = b[0]
		var r: float = b[1]
		for m in [-1, 0, 1]:
			var sx: float = p.x + dx + m * W
			if sx + r < 0 or sx - r > W:
				continue
			var y := p.y + off - TILE_H
			while y - r < H:
				if y + r > 0:
					n.draw_texture_rect(haze_tex, Rect2(sx - r, y - r, 2 * r, 2 * r), false, b[2])
				y += TILE_H


func _fighter_xf(n: CanvasItem, f: Fighter) -> void:
	var rc := cos(f.roll)
	n.draw_set_transform(f.pos, f.head - PI / 2, Vector2(max(0.08, abs(rc)) * (1.0 if rc >= 0 else -1.0), 1))


func _ship_pts(at: Vector2, w: float, h: float) -> PackedVector2Array:
	return PackedVector2Array([at + Vector2(0, -h / 2), at + Vector2(w / 2, h / 2), at + Vector2(0, h / 2), at + Vector2(-w / 2, h / 2)])


# cień statków: pozycje do shadera (sylwetki liczy obj_shadow.gdshader, przesunięcie wg wysokości terenu)
func _update_shadow_params() -> void:
	var m: ShaderMaterial = obj_sh.material
	var arr := PackedVector4Array()
	for f in fl:
		if f.out or f.t < 0 or arr.size() >= 12:
			continue
		var rc := cos(f.roll)
		arr.append(Vector4(f.pos.x, f.pos.y, f.head - PI / 2, max(0.08, abs(rc)) * (1.0 if rc >= 0 else -1.0)))
	m.set_shader_parameter("n_obj", arr.size())
	arr.resize(12)
	m.set_shader_parameter("obj", arr)
	m.set_shader_parameter("ship", Vector3(ship.x, ship.y, 1.0 if alive else 0.0))
	m.set_shader_parameter("scroll", scroll)


func _draw_actors(n: Node2D) -> void:
	for s in shots:
		n.draw_rect(Rect2(s.x - 3, s.y - 11, 6, 22), Color("9fe8ff"))
	var fs := Rect2(-F_SIZE / 2, -F_SIZE / 2, F_SIZE, F_SIZE)
	for f in fl:
		if f.out or f.t < 0:
			continue
		_fighter_xf(n, f)
		n.draw_texture_rect(f1_tex, fs, false, Color.WHITE if cos(f.roll) >= 0 else Color(0.5, 0.5, 0.5))
	n.draw_set_transform(Vector2.ZERO)
	for e in eshots:
		n.draw_circle(e.pos, 8, Color("ffe11a"))
		n.draw_circle(e.pos, 4, Color.WHITE)
	if alive and not (inv > 0 and int(inv * 10) % 2 == 1):
		var tilt: float = clamp(ship_vx / 600.0, -1.0, 1.0)
		var a: float = abs(tilt)
		var w := 78.0 * (1.0 - 0.2 * a)
		var base := SHIP_COL.lerp(Color.BLACK if tilt < 0 else Color.WHITE, 0.4 * a)
		var right := base.lerp(Color.WHITE, 0.25)
		var c := ship + Vector2(0, 4)
		var top := c + Vector2(0, -35)
		n.draw_colored_polygon(PackedVector2Array([top, c + Vector2(-w / 2, 35), c + Vector2(w / 2, 35)]), base)
		n.draw_colored_polygon(PackedVector2Array([top, c + Vector2(0, 35), c + Vector2(w / 2, 35)]), right)
	for p in parts:
		var col := p.col
		col.a = clamp(p.t * 2.0, 0.0, 1.0)
		n.draw_rect(Rect2(p.pos - Vector2(3, 3), Vector2(6, 6)), col)
	for f in floats:
		n.draw_string(font, f[0] - Vector2(W / 2, 0), f[1], HORIZONTAL_ALIGNMENT_CENTER, W, 52, Color("ffc61a"))
	n.draw_string(font, Vector2(0, H - 24), VERSION, HORIZONTAL_ALIGNMENT_CENTER, W, 22, Color(1, 1, 1, 0.5))
	if over:
		n.draw_rect(Rect2(0, 0, W, H), Color(0, 0, 0, 0.6))
		n.draw_string(font, Vector2(0, H / 2 - 30), "KONIEC GRY", HORIZONTAL_ALIGNMENT_CENTER, W, 72, Color.WHITE)
		n.draw_string(font, Vector2(0, H / 2 + 50), "Wynik: %d – dotknij, by zagrać ponownie" % score, HORIZONTAL_ALIGNMENT_CENTER, W, 34, Color("e8eefc"))
