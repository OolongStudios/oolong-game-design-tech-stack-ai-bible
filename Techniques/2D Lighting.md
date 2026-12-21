---
type: technique
engines: [unreal, unity, godot, web]
layer: [lighting]
aliases: [2D Lights, Normal-Mapped Sprites]
combos: ["[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Real-time lights and shadows on 2D sprites, useful for mood in 2D and HD-2D: https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html
**Use:** day and night, torches, normal-mapped sprites
**In each engine:** Unreal: Lit Sprite Material (normal-mapped sprites lit by Lumen) · Unity: 2D Renderer with Light 2D, Shadow Caster 2D and secondary textures (_NormalMap) · Godot: PointLight2D, DirectionalLight2D, LightOccluder2D, CanvasTexture for normal maps, CanvasModulate · Web: PixiJS filters or custom shaders
