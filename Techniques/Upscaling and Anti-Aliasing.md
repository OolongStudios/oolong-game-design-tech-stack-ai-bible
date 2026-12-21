---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering]
aliases: [TSR, STP, FSR, TAA, Upscaling]
combos: ["[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Temporal upscalers and AA, useful for rendering at lower resolution and keeping edges smooth: https://docs.godotengine.org/en/stable/tutorials/3d/3d_antialiasing.html
**Use:** every 3D game that needs speed on mid-range GPUs
**In each engine:** Unreal: TSR (Temporal Super Resolution) · Unity: STP (Spatial-Temporal Post-processing) · Godot: TAA + FSR 2.2 · Web: browser MSAA, cap the pixel ratio (dpr 1 to 2)
