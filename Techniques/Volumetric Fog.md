---
type: technique
engines: [unreal, unity, godot, web]
layer: [lighting]
aliases: [Fog, God Rays]
combos: ["[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Fog that light scatters through, useful for mood, light shafts and depth: https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html
**Use:** atmosphere, god rays, hiding distance
**In each engine:** Unreal: Exponential Height Fog with volumetric fog, Local Fog Volumes, Volumetric Cloud · Unity: HDRP volumetric fog; URP needs a renderer feature or asset · Godot: VolumetricFog + FogVolume · Web: Three.js Fog / FogExp2 (not volumetric)
