---
type: pipeline
engines: [unreal, unity, godot]
layer: [art, build]
aliases: [.blend Import]
combos: ["[[Blender]]", "[[Godot 4]]", "[[Unity]]", "[[Unreal Engine 5]]"]
---
How each engine takes models from [[Blender]]: Godot https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html · Unity https://docs.unity3d.com/Manual/HOWTO-ImportObjectBlender.html
**Use:** keep the .blend as the source and let the engine import it
**In each engine:** [[Godot 4|Godot]]: imports .blend directly (needs Blender's path in Editor Settings) · [[Unity]]: imports .blend directly (needs Blender installed) · [[Unreal Engine 5|Unreal]]: no .blend import, export FBX, glTF or USD · [[HTML5 Web Games|Web]]: export .glb for [[Three.js]]
