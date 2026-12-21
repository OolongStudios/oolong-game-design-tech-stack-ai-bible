---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering]
aliases: [Y-Sort, Sorting Layers, Depth Sorting]
---
Which sprite draws in front, useful for top-down and isometric depth: https://docs.godotengine.org/en/stable/classes/class_canvasitem.html
**Use:** characters walking behind and in front of props
**In each engine:** [[Unreal Engine 5|Unreal]]: Translucency Sort Policy: Sort Along Axis · [[Unity]]: Sorting Layers, Order in Layer, Sorting Group, Transparency Sort Mode: Custom Axis · [[Godot 4|Godot]]: Y Sort Enabled, z_index · [[HTML5 Web Games|Web]]: PixiJS zIndex with sortableChildren
