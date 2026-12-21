---
type: technique
engines: [unreal, unity, godot, web, any]
layer: [rendering, scripting]
aliases: [Shaders, Shader Graph, HLSL, GLSL, WGSL]
---
How each engine writes custom shaders, in nodes or code: https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/shading_language.html
**Use:** custom looks, effects and post-processing
**In each engine:** [[Unreal Engine 5|Unreal]]: Material Editor nodes, Substrate, HLSL in Custom nodes · [[Unity]]: Shader Graph, HLSL · [[Godot 4|Godot]]: .gdshader (GLSL-like text) or VisualShader · [[HTML5 Web Games|Web]]: GLSL, WGSL, TSL (Three.js) · [[Blender]]: shader nodes, MaterialX for interchange
**AI view:** text shaders (Godot .gdshader, HLSL, GLSL, WGSL, TSL) are easy for an AI; node graphs in Unreal's Material Editor are not
