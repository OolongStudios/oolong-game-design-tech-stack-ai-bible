---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering]
aliases: [Culling]
combos: ["[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Skipping objects hidden behind others, useful for dense levels and cities: https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html
**Use:** indoor levels and towns with lots of blocking walls
**In each engine:** Unreal: on by default, with Nanite's own culling · Unity: GPU Occlusion Culling (with GPU Resident Drawer) · Godot: OccluderInstance3D (baked occluders) · Web: frustum culling only, unless you add your own
