---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering]
aliases: [LOD, HLOD, Level of Detail]
---
Simpler meshes at distance (LOD) and merged proxies for far groups (HLOD), useful for big views: https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html
**Use:** open areas and long sight lines
**In each engine:** [[Unreal Engine 5|Unreal]]: [[Nanite]] (no LODs needed) and HLOD · [[Unity]]: LOD Group · [[Godot 4|Godot]]: automatic mesh LOD + Visibility Ranges (HLOD) · [[HTML5 Web Games|Web]]: THREE.LOD
