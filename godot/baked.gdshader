shader_type spatial;
// Scena z Blendera v16: światło i cienie są już wypalone w teksturze.
// Godot dokłada tylko cienie na żywo (statek, myśliwce, obiekty do zniszczenia) – przyciemnia kolor tekstury.
render_mode specular_disabled, ambient_light_disabled;

uniform sampler2D tex : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform float shadow_k = 0.5;
uniform bool receive = true;

void fragment() {
	ALBEDO = texture(tex, UV).rgb;
}

void light() {
	DIFFUSE_LIGHT += vec3(receive ? mix(shadow_k, 1.0, ATTENUATION) : 1.0);
}
