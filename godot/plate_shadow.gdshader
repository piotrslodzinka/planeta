// Cień płyt na gruncie: sylwetka kafla (z przezroczystości), czarna, rozmyta (jak PP_SHADOW w wersji HTML)
shader_type canvas_item;

uniform float strength = 0.75;
uniform float blur_px = 6.0;

void fragment() {
	vec2 px = TEXTURE_PIXEL_SIZE * blur_px;
	float s = 0.0;
	for (int i = -1; i <= 1; i++) {
		for (int j = -1; j <= 1; j++) {
			s += texture(TEXTURE, UV + vec2(float(i), float(j)) * px).a;
		}
	}
	COLOR = vec4(0.0, 0.0, 0.0, s / 9.0 * strength);
}
