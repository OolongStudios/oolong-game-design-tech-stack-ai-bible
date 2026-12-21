---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering, art]
aliases: [Pixel Perfect, Nearest Filtering]
---
The settings that keep pixel art crisp and steady, useful for 2D and HD-2D games: https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html
**Use:** any game with pixel-art sprites or textures
**In each engine:** [[Unreal Engine 5|Unreal]]: nearest texture filtering, PPU (pixels per unit), OrthoWidth · [[Unity]]: Pixel Perfect Camera, Point filter mode · [[Godot 4|Godot]]: Texture Filter Nearest, Snap 2D Transforms to Pixel, viewport stretch mode · [[HTML5 Web Games|Web]]: PixiJS scaleMode 'nearest' + roundPixels; Canvas imageSmoothingEnabled = false
