// Cień statku i myśliwców liczony na karcie graficznej, punkt po punkcie (jak drawObjShadows w wersji HTML):
// dla każdego piksela ekranu: wysokość terenu z mapy -> skąd pada promień słońca -> czy tam jest sylwetka statku (maska).
shader_type canvas_item;

uniform sampler2D hmap : filter_linear, repeat_disable;   // 8 map wysokości sklejonych w pionie (kafel 1 na dole)
uniform sampler2D mask : filter_linear, repeat_disable;   // sylwetki statków bez przesunięcia (pół rozdzielczości)
uniform float scroll = 0.0;
uniform float view_h = 1600.0;
uniform float view_w = 900.0;
uniform float total_h = 14400.0;
uniform float alt = 3.5;                     // wysokość lotu nad gruntem (m), PP_ALT
uniform vec2 sun = vec2(36.9, 63.0);         // przesunięcie cienia na 1 m różnicy wysokości, PP_SUN
uniform vec2 hr = vec2(-0.3, 3.5);           // zakres wysokości map (m), PP_HR

void fragment() {
	vec2 g = UV * vec2(view_w, view_h);
	float wy = scroll + view_h - g.y;
	float h = -0.12;
	if (wy >= 0.0 && wy < total_h) {
		h = hr.x + texture(hmap, vec2(g.x / view_w, 1.0 - wy / total_h)).r * (hr.y - hr.x);
	}
	vec2 q = (g - (alt - h) * sun) / vec2(view_w, view_h);
	float a = 0.0;
	if (q.x >= 0.0 && q.y >= 0.0 && q.x <= 1.0 && q.y <= 1.0) {
		a = texture(mask, q).a;
	}
	COLOR = vec4(0.0, 0.0, 0.0, a);
}
