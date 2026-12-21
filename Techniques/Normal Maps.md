---
type: technique
engines: [unreal, unity, godot, web, any]
layer: [art, rendering]
aliases: [MikkTSpace, Normal Map]
combos: ["[[Blender Keywords]]", "[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Surface detail baked into a texture, useful for high-poly look on low-poly meshes: https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html
**Use:** bake from high to low poly in [[Blender]] with MikkTSpace tangents so all engines shade it the same
**In each engine:** Unreal: DirectX-style (green channel down) · Unity, Godot, Blender, glTF and Three.js: OpenGL-style (green up); flip the green channel when moving maps to or from Unreal
