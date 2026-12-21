---
type: technique
engines: [unreal, unity, godot, web, any]
layer: [build, art]
aliases: [Scale, Units]
combos: ["[[Blender in Game Engines]]"]
---
How big one unit is in each engine, useful for models that import at the right size: https://docs.godotengine.org/en/stable/tutorials/3d/introduction_to_3d.html
**Use:** set it once in Blender and every export lands at the right size
**In each engine:** [[Unreal Engine 5|Unreal]]: 1 unit = 1 cm · [[Unity]]: 1 unit = 1 m · [[Godot 4|Godot]]: 1 unit = 1 m · glTF and Three.js: 1 m · [[Blender]]: work in meters and apply transforms (scale 1, rotation 0) before export
