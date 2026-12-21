---
type: technique
engines: [unreal, unity, godot, web, any]
layer: [art, rendering]
aliases: [ORM, Channel Packing]
---
Packing AO, roughness and metallic into one texture's channels, useful for fewer texture reads and cross-engine assets: https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html
**Use:** PBR materials exported from [[Blender]] or a texturing app
**In each engine:** [[Unreal Engine 5|Unreal]]: ORM (R = AO, G = Roughness, B = Metallic) · [[Godot 4|Godot]]: ORMMaterial3D, same layout · Web/glTF: occlusion R, roughness G, metallic B · [[Unity|Unity URP]]: different, Metallic map with R = Metallic and A = Smoothness (1 minus roughness), AO as its own map · [[Blender]]: save packed maps as linear, albedo as sRGB
