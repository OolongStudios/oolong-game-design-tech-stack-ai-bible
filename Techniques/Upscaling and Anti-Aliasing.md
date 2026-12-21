---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering]
aliases: [TSR, STP, FSR, TAA, Upscaling]
---
Temporal upscalers and AA, useful for rendering at lower resolution and keeping edges smooth: https://docs.godotengine.org/en/stable/tutorials/3d/3d_antialiasing.html
**Use:** every 3D game that needs speed on mid-range GPUs
**In each engine:** [[Unreal Engine 5|Unreal]]: TSR (Temporal Super Resolution) · [[Unity]]: STP (Spatial-Temporal Post-processing) · [[Godot 4|Godot]]: TAA + FSR 2.2 · [[HTML5 Web Games|Web]]: browser MSAA, cap the pixel ratio (dpr 1 to 2)
