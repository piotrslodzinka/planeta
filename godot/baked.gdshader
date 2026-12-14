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

varying float v_rough;
varying float v_f0;
varying float v_sun;

void fragment() {
	vec4 m = use_mat ? texture(mat_tex, UV) : vec4(0.0, 0.6, 1.0, 1.0);
	ALBEDO = texture(tex, UV).rgb;
	// szczeliny i cienie z wypalenia nie lśnią
	float occ = clamp(dot(ALBEDO, vec3(0.333)) * 5.0, 0.0, 1.0);
	vec3 n = normalize((INV_VIEW_MATRIX * vec4(NORMAL, 0.0)).xyz);
	if (use_nrm) {
		vec3 nb = texture(nrm_tex, UV).rgb * 2.0 - 1.0;
		n = normalize(vec3(nb.x, nb.z, -nb.y));
		NORMAL = normalize((VIEW_MATRIX * vec4(n, 0.0)).xyz);
	}
	vec3 p = (INV_VIEW_MATRIX * vec4(VERTEX, 1.0)).xyz;
	vec3 v = normalize(CAMERA_POSITION_WORLD - p);
	vec3 r = reflect(-v, n);
	float f0 = max(m.r, f0_min);
	float fres = f0 + (1.0 - f0) * pow(1.0 - max(dot(n, v), 0.0), 5.0);
	vec2 suv = vec2(atan(r.x, -r.z) / 6.2831853 + 0.5, acos(clamp(r.y, -1.0, 1.0)) / 3.1415927);
	vec3 e = textureLod(sky, suv, m.g * 7.0).rgb;
	EMISSION = use_mat ? e * fres * env_k * occ * (1.0 - 0.6 * m.g) : vec3(0.0);
	v_rough = clamp(m.g, 0.08, 1.0);
	v_f0 = f0;
	v_sun = m.b * occ;
}

void light() {
	DIFFUSE_LIGHT += vec3(receive ? mix(shadow_k, 1.0, ATTENUATION) : 1.0);
	if (use_mat) {
		vec3 h = normalize(LIGHT + VIEW);
		float nh = max(dot(NORMAL, h), 0.0);
		float a2 = pow(v_rough, 4.0);
		float d = a2 / (3.1415927 * pow(nh * nh * (a2 - 1.0) + 1.0, 2.0));
		float f = v_f0 + (1.0 - v_f0) * pow(1.0 - max(dot(h, VIEW), 0.0), 5.0);
		SPECULAR_LIGHT += sun_col * sun_k * d * f * 0.25 * v_sun * (receive ? ATTENUATION : 1.0);
	}
}
