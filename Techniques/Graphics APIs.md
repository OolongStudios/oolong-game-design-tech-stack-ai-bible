---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering, build]
aliases: [RHI, Rendering Backend]
---
The GPU API underneath each engine, useful for knowing what runs where: https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html
**Use:** choosing platforms and renderers
**In each engine:** [[Unreal Engine 5|Unreal]]: RHI over DirectX 12, Vulkan, Metal · [[Unity]]: DirectX 11/12, Vulkan, Metal, WebGL 2 and WebGPU for web · [[Godot 4|Godot]]: RenderingDevice (Vulkan, Direct3D 12, Metal) for Forward+ and Mobile, OpenGL / WebGL 2 for Compatibility · [[HTML5 Web Games|Web]]: [[WebGL]], [[WebGPU]]
