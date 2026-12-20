---
type: technique
engines: [unreal, unity, godot, web]
layer: [lighting]
aliases: [GI, Bounce Lighting]
combos: ["[[Lumen]]", "[[URP vs HDRP]]"]
---
Bounced light between surfaces, useful for 3D scenes that look grounded: Godot https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html · Unity https://docs.unity3d.com/Manual/Lightmappers.html
**Use:** baked for static scenes, real-time for moving light
**In each engine:** Unreal: [[Lumen]] or baked lightmaps · Unity: baked lightmaps, light probes, Adaptive Probe Volumes · Godot: LightmapGI (baked), VoxelGI, SDFGI · Web: baked lightmaps in [[Three.js]]
