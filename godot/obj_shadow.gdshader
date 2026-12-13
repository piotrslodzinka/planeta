// Cień statku i myśliwców liczony na karcie graficznej, punkt po punkcie (jak drawObjShadows w wersji HTML):
// dla każdego piksela ekranu: wysokość terenu z mapy -> skąd pada promień słońca -> czy tam jest statek.
// Sylwetki liczone wprost w shaderze (pozycje statków w tablicy) – bez dodatkowego bufora, działa tak samo na telefonach.
shader_type canvas_item;

uniform sampler2D hmap : filter_linear, repeat_disable;   // 8 map wysokości sklejonych w pionie (kafel 1 na dole)
uniform sampler2D ftex : filter_linear, repeat_disable;   // grafika myśliwca (f1)
uniform float scroll = 0.0;
uniform float view_h = 1600.0;
uniform float view_w = 900.0;
uniform float total_h = 14400.0;
uniform float alt = 3.5;                     // wysokość lotu nad gruntem (m), PP_ALT
uniform vec2 sun = vec2(36.9, 63.0);         // przesunięcie cienia na 1 m różnicy wysokości, PP_SUN
uniform vec2 hr = vec2(-0.3, 3.5);           // zakres wysokości map (m), PP_HR
uniform float f_size = 94.0;                 // myśliwiec na ekranie
uniform int n_obj = 0;
uniform vec4 obj[12];                        // myśliwce: x, y, obrót, skala w poprzek (obrót wokół osi)
uniform vec3 ship = vec3(0.0, 0.0, 0.0);     // statek gracza: x, y, widoczny (1/0)

float edge(vec2 a, vec2 b, vec2 p) {
	return (b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x);
}

bool in_tri(vec2 a, vec2 b, vec2 c, vec2 p) {
	float d1 = edge(a, b, p);
	float d2 = edge(b, c, p);
	float d3 = edge(c, a, p);
	return !((d1 < 0.0 || d2 < 0.0 || d3 < 0.0) && (d1 > 0.0 || d2 > 0.0 || d3 > 0.0));
}

void fragment() {
	vec2 g = UV * vec2(view_w, view_h);
	float wy = scroll + view_h - g.y;
	float h = -0.12;
	if (wy >= 0.0 && wy < total_h) {
		h = hr.x + texture(hmap, vec2(g.x / view_w, 1.0 - wy / total_h)).r * (hr.y - hr.x);
	}
	vec2 q = g - (alt - h) * sun;            // skąd pada promień słońca na ten piksel
	float a = 0.0;
	for (int i = 0; i < 12; i++) {
		if (i >= n_obj) {
			break;
		}
		vec4 o = obj[i];
		vec2 d = q - o.xy;
		if (abs(d.x) > f_size || abs(d.y) > f_size) {
			continue;
		}
		float c = cos(o.z);
		float s = sin(o.z);
		vec2 l = vec2(c * d.x + s * d.y, -s * d.x + c * d.y);
		l.x /= o.w;
		vec2 uv = l / f_size + 0.5;
		if (uv.x >= 0.0 && uv.y >= 0.0 && uv.x <= 1.0 && uv.y <= 1.0) {
			a = max(a, texture(ftex, uv).a * 0.5);
		}
	}
	if (ship.z > 0.5) {
		float k = 0.9;
		vec2 top = ship.xy + vec2(0.0, -46.0 * k);
		vec2 mid = ship.xy + vec2(0.0, 16.0 * k);
		if (in_tri(top, ship.xy + vec2(38.0 * k, 30.0 * k), mid, q) || in_tri(top, mid, ship.xy + vec2(-38.0 * k, 30.0 * k), q)) {
			a = max(a, 0.35);
		}
	}
	COLOR = vec4(0.0, 0.0, 0.0, a);
}
