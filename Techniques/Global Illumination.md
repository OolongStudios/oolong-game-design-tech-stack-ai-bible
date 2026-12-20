---
type: technique
engines: [unreal, unity, godot, web]
layer: [lighting]
aliases: [GI, Bounce Lighting]
combos: ["[[Lumen]]", "[[URP vs HDRP]]"]
---
Light that bounces off surfaces to light other surfaces, instead of only direct light from each lamp.
**Use:** any 3D game that should look grounded; choose baked for static scenes and speed, real-time for moving light
**Not for:** flat or unlit stylized art
**In each engine:** Unreal: [[Lumen]] (real-time) or baked lightmaps · Unity: baked lightmaps and light probes, Adaptive Probe Volumes, real-time options in HDRP ([[URP vs HDRP]]) · Godot 4: LightmapGI (baked), VoxelGI (real-time, per area), SDFGI (real-time, large open scenes, Forward+ only) · Web ([[Three.js]]): baked lightmaps and environment maps; real-time GI is rare
