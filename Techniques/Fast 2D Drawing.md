---
type: technique
engines: [godot]
layer: [rendering]
aliases: [Custom Drawing, _draw, Cached Meshes, GPU Drawing]
combos: ["[[GPU vs CPU Work]]", "[[Performance Budget]]", "[[GPU Instancing and Batching]]"]
---
Drawing shapes in Godot's `_draw()` from meshes made once, instead of rebuilding them on the CPU on every call: https://docs.godotengine.org/en/stable/tutorials/2d/custom_drawing_in_2d.html
**Use:** games drawn in code: arcade screens, vector looks, minimaps, HUD dials
**Not for:** a handful of shapes, or a shape whose outline changes every frame (a cached mesh never gets reused)
**Settings:** `draw_circle`, `draw_arc`, `draw_colored_polygon` and an unfilled `draw_rect` build a new GPU buffer on every call: 13 to 20 microseconds each, against about 1 for a cached mesh

- **Circle:** one unit disc mesh, drawn with `draw_mesh` and moved, scaled and tinted by its transform and color.
- **Arc:** cache a mesh per radius, sweep, point count and width. Cache it the second time it is seen, so arcs that keep changing size don't fill the cache.
- **Triangle or dent-free quad:** `draw_primitive`. **Rectangle outline:** four filled rectangles that don't overlap.
- **Scenery that never changes:** bake it into one mesh once; after that it is a single draw.
- **Tile floors:** bake in chunks, such as 8×8 tiles.
- **Screens inside the world:** redraw once per game tick, not every rendered frame, and switch off the SubViewports nobody can see.

```gdscript
static var disc := make_disc(64)   # an ArrayMesh of radius 1, built once
func circle(p: Vector2, r: float, c: Color) -> void:
	draw_mesh(disc, null, Transform2D(0, Vector2(r, r), 0, p), c)
```
**Proven in:** ArcadeTogether: its slowest cabinet went from 8.9 ms a frame to 1.0 ms or less (RTX 5070, 1920×1080), looking the same
