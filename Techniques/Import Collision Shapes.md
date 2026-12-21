---
type: technique
engines: [unreal, unity, godot, web]
layer: [physics, build]
aliases: [Collision Prefixes, UCX]
combos: ["[[Blender in Game Engines]]", "[[Blender Keywords]]", "[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Marking collision meshes in the model file so the engine builds collision on import: https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html
**Use:** levels and props modelled in [[Blender]]
**In each engine:** Unreal: name prefixes UCX_ (convex), UBX_ (box), USP_ (sphere) · Godot: name suffixes like -col and -colonly · Unity: Generate Colliders on import or a Mesh Collider · Web: build colliders in Rapier or use three-mesh-bvh
