---
type: technique
engines: [unreal, unity, godot, web]
layer: [physics, build]
aliases: [Collision Prefixes, UCX]
combos: ["[[Blender in Game Engines]]"]
---
Marking collision meshes in the model file so the engine builds collision on import: https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html
**Use:** levels and props modelled in [[Blender]]
**In each engine:** [[Unreal Engine 5|Unreal]]: name prefixes UCX_ (convex), UBX_ (box), USP_ (sphere) · [[Godot 4|Godot]]: name suffixes like -col and -colonly · [[Unity]]: Generate Colliders on import or a Mesh Collider · [[HTML5 Web Games|Web]]: build colliders in Rapier or use three-mesh-bvh
