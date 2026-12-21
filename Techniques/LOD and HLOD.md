---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering]
aliases: [LOD, HLOD, Level of Detail]
combos: ["[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Simpler meshes at distance (LOD) and merged proxies for far groups (HLOD), useful for big views: https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html
**Use:** open areas and long sight lines
**In each engine:** Unreal: [[Nanite]] (no LODs needed) and HLOD · Unity: LOD Group · Godot: automatic mesh LOD + Visibility Ranges (HLOD) · Web: THREE.LOD
