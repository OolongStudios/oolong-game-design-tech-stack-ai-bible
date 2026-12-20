---
type: pipeline
engines: [unreal, unity, godot]
layer: [art, build]
aliases: [.blend Import]
combos: ["[[Blender]]", "[[Godot 4]]", "[[Unity]]", "[[Unreal Engine 5]]"]
---
How each engine takes models from [[Blender]].
**Use:** keep the .blend as the source file and let the engine import it where it can, so edits stay one step
**Not for:** web games → export glTF (.glb) for [[Three.js]]
**In each engine:** Godot 4: imports .blend directly by running Blender in the background to export glTF (set the Blender path in Editor Settings) · Unity: imports .blend directly by running Blender in the background (Blender must be installed); otherwise use FBX · Unreal: no .blend import, export FBX, glTF or USD
**AI view:** with direct .blend import, an AI can change a model with a bpy script and the engine picks it up on the next import
