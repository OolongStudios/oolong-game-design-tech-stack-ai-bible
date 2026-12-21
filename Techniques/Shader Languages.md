---
type: technique
engines: [unreal, unity, godot, web, any]
layer: [rendering, scripting]
aliases: [Shaders, Shader Graph, HLSL, GLSL, WGSL]
combos: ["[[Blender Keywords]]", "[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
How each engine writes custom shaders, in nodes or code: https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/shading_language.html
**Use:** custom looks, effects and post-processing
**In each engine:** Unreal: Material Editor nodes, Substrate, HLSL in Custom nodes · Unity: Shader Graph, HLSL · Godot: .gdshader (GLSL-like text) or VisualShader · Web: GLSL, WGSL, TSL (Three.js) · Blender: shader nodes, MaterialX for interchange
**AI view:** text shaders (Godot .gdshader, HLSL, GLSL, WGSL, TSL) are easy for an AI; node graphs in Unreal's Material Editor are not
