---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering]
aliases: [Culling]
---
Skipping objects hidden behind others, useful for dense levels and cities: https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html
**Use:** indoor levels and towns with lots of blocking walls
**In each engine:** [[Unreal Engine 5|Unreal]]: on by default, with Nanite's own culling · [[Unity]]: GPU Occlusion Culling (with GPU Resident Drawer) · [[Godot 4|Godot]]: OccluderInstance3D (baked occluders) · [[HTML5 Web Games|Web]]: frustum culling only, unless you add your own
