---
type: technique
engines: [unreal, unity, godot, web, any]
layer: [art, rendering]
aliases: [ORM, Channel Packing]
combos: ["[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Packing AO, roughness and metallic into one texture's channels, useful for fewer texture reads and cross-engine assets: https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html
**Use:** PBR materials exported from [[Blender]] or a texturing app
**In each engine:** Unreal: ORM (R = AO, G = Roughness, B = Metallic) · Godot: ORMMaterial3D, same layout · Web/glTF: occlusion R, roughness G, metallic B · Unity URP: different, Metallic map with R = Metallic and A = Smoothness (1 minus roughness), AO as its own map · Blender: save packed maps as linear, albedo as sRGB
