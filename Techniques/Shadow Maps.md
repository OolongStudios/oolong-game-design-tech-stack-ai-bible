---
type: technique
engines: [unreal, unity, godot, web]
layer: [lighting]
aliases: [Shadows, VSM, Cascaded Shadow Maps]
---
How each engine draws real-time shadows, useful for picking shadow settings per platform: https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html
**Use:** any lit 3D scene; tune resolution and cascades for the camera distance
**In each engine:** [[Unreal Engine 5|Unreal]]: Virtual Shadow Maps (VSM), ray-traced shadows · [[Unity]]: shadow atlas up to 8192, directional cascades 1 to 4, soft shadows (PCF), Shadowmask for mixed lighting · [[Godot 4|Godot]]: DirectionalLight3D PSSM 4 splits, soft shadows (PCSS-style), AreaLight3D soft shadows (4.7) · [[HTML5 Web Games|Web]]: Three.js shadow maps on lights (PCF soft)
