shader_type spatial;
// Scena z Blendera: światło rozproszone wypalone w teksturze (tex).
// v0.5: połysk na żywo z mapy materiału (mat_tex: R = siła odbicia, G = chropowatość, B = światło słońca):
// odbicie nieba (sky, ten sam obraz co w Blenderze); nrm_tex = wgniecenia i krawędzie (normalne w osiach Blendera) i błysk słońca zmieniają się, gdy płyty przesuwają się po ekranie.
// Godot dokłada też cienie na żywo (statek, myśliwce, obiekty do zniszczenia).
render_mode ambient_light_disabled;

uniform sampler2D tex : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D mat_tex : hint_default_black, filter_linear_mipmap, repeat_disable;
uniform sampler2D nrm_tex : hint_default_white, filter_linear_mipmap, repeat_disable;
uniform bool use_nrm = false;
uniform sampler2D sky : source_color, filter_linear_mipmap, repeat_enable;
uniform bool use_mat = false;
uniform bool receive = true;
uniform float shadow_k = 0.5;
uniform float env_k = 1.6;
uniform float sun_k = 5.0;
uniform float f0_min = 0.08;
uniform vec3 sun_col = vec3(1.0, 0.95, 0.88);
// v0.9: teren w jednym kolorze (scena z Blendera v19, mono = true): tekstura to samo światło na neutralnej szarości, kolor nakłada gra.
// mat_tex: R = farba, G = rodzaj (0 = własny kolor: grunt planety, 0,5 = matowe obiekty i farba, 1 = połyskująca płyta), B = słońce.
// Jednostki w powietrzu tego materiału nie używają, więc zostają tak jasne jak były.
uniform bool mono = false;
uniform vec3 plate_col : source_color = vec3(0.149, 0.149, 0.353);   // kolor płyt i wszystkich obiektów: #26265a
uniform float neutral = 0.18;         // szarość w wypaleniu (NEUTRAL w skrypcie v19)
uniform float mono_k = 0.25;           // jasność terenu
uniform float paint_k = 1.8;          // dodatkowa jasność napisów i pasów (w wypaleniu są już 2× jaśniejsze od płyt)
uniform float planet_k = 0.85;        // przyciemnienie gruntu planety i nazw sekcji
uniform float gloss_k = 0.3;          // siła połysku płyt
uniform float gloss_tint = 1.0;       // ile koloru płyty w odbiciu (0 = białe odbicie rozjaśnia granat na szaro)
uniform float plate_rough = 0.1;      // chropowatość płyt: mniej = ostrzejsze odbicie nieba (szkło ok. 0,1)
uniform float bump_k = 0.0;           // siła wgnieceń i rys na płytach (0 = idealnie gładkie)
uniform float section_k = 1.25;       // v1.0: jasność nazw sekcji
uniform float streak_k = 1.1;         // v1.0: smugi światła przesuwające się po gładkich płytach (0 = bez)
uniform bool own = false;             // v1.0: grunt planety (GR_NN) – zostaje w swoim kolorze
varying vec3 v_tint;

varying float v_rough;
varying float v_f0;
varying float v_sun;

void fragment() {
	vec4 m = use_mat ? texture(mat_tex, UV) : vec4(0.0, 0.6, 1.0, 1.0);
	ALBEDO = texture(tex, UV).rgb;
	// szczeliny i cienie z wypalenia nie lśnią
	float occ = clamp(dot(ALBEDO, vec3(0.333)) * 5.0, 0.0, 1.0);
	float gloss = 1.0;
	v_tint = vec3(1.0);
	if (mono) {
		// nazwy sekcji: zieleń rozpoznana z ostrej tekstury koloru
		float green = smoothstep(1.15, 1.5, ALBEDO.g / max(max(ALBEDO.r, ALBEDO.b), 0.001));
		float one = own ? 0.0 : clamp(m.g * 2.0, 0.0, 1.0) * (1.0 - green);
		float lum = dot(ALBEDO, vec3(0.2126, 0.7152, 0.0722));
		vec3 col = plate_col * (lum / neutral) * mono_k * mix(1.0, paint_k, m.r);
		ALBEDO = mix(ALBEDO * mix(planet_k, section_k, own ? 0.0 : green), col, one);
		gloss = clamp(m.g * 2.0 - 1.0, 0.0, 1.0) * gloss_k;
		v_tint = mix(vec3(1.0), plate_col / max(plate_col.b, 0.001), gloss_tint);
		m.r = 0.13;
		m.g = plate_rough;
	}
	vec3 n = normalize((INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz);
	if (use_nrm) {
		vec3 nb = texture(nrm_tex, UV).rgb * 2.0 - 1.0;
		n = normalize(mix(n, normalize(vec3(nb.x, nb.z, -nb.y)), mono ? bump_k : 1.0));
		NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.0)).xyz);
	}
	vec3 p = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xyz;
	vec3 v = normalize(CAMERA_POSITION_WORLD - p);
	vec3 r = reflect(-v, n);
	float f0 = max(m.r, f0_min);
	float fres = f0 + (1.0 - f0) * pow(1.0 - max(dot(n, v), 0.0), 5.0);
	vec2 suv = vec2(atan(r.x, -r.z) / 6.2831853 + 0.5, acos(clamp(r.y, -1.0, 1.0)) / 3.1415927);
	vec3 e = textureLod(sky, suv, m.g * 7.0).rgb;
	EMISSION = use_mat ? e * fres * env_k * occ * (1.0 - 0.6 * m.g) * gloss * v_tint : vec3(0.0);
	if (mono && use_mat) {
		// miękkie pasy światła w odbiciu: stoją względem kamery, więc przesuwają się po jadących płytach
		float q = r.x * 1.1 + r.z * 0.75;
		float st = exp(-pow((q - 0.02) / 0.035, 2.0)) + 0.6 * exp(-pow((q - 0.13) / 0.015, 2.0)) + 0.5 * exp(-pow((q + 0.24) / 0.05, 2.0));
		EMISSION += st * streak_k * gloss * occ * plate_col * max(n.y, 0.0);
	}
	v_rough = clamp(m.g, 0.08, 1.0);
	v_f0 = f0;
	v_sun = m.b * occ * gloss;
}

void light() {
	DIFFUSE_LIGHT += vec3(receive ? mix(shadow_k, 1.0, ATTENUATION) : 1.0);
	if (use_mat) {
		vec3 h = normalize(LIGHT + VIEW);
		float nh = max(dot(NORMAL, h), 0.0);
		float a2 = pow(v_rough, 4.0);
		float d = a2 / (3.1415927 * pow(nh * nh * (a2 - 1.0) + 1.0, 2.0));
		float f = v_f0 + (1.0 - v_f0) * pow(1.0 - max(dot(h, VIEW), 0.0), 5.0);
		SPECULAR_LIGHT += sun_col * v_tint * sun_k * d * f * 0.25 * v_sun * (receive ? ATTENUATION : 1.0);
	}
}
