---
type: technique
engines: [unreal, unity, godot, web]
layer: [lighting]
aliases: [GI, Bounce Lighting]
combos: ["[[Lumen]]", "[[URP vs HDRP]]"]
---
Bounced light between surfaces, useful for 3D scenes that look grounded: https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html
**Use:** baked for static scenes, real-time for moving light
**In each engine:** [[Unreal Engine 5|Unreal]]: [[Lumen]] (Lumen Lite in 5.8), baked lightmaps, Volumetric Lightmap · [[Unity]]: Surface Cache GI (real-time, 6.7), Adaptive Probe Volumes, Progressive GPU Lightmapper · [[Godot 4|Godot]]: SDFGI, VoxelGI, LightmapGI · [[HTML5 Web Games|Web]]: baked lightmaps and PMREM environment lighting in [[Three.js]]
