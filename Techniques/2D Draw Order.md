---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering]
aliases: [Y-Sort, Sorting Layers, Depth Sorting]
combos: ["[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Which sprite draws in front, useful for top-down and isometric depth: https://docs.godotengine.org/en/stable/classes/class_canvasitem.html
**Use:** characters walking behind and in front of props
**In each engine:** Unreal: Translucency Sort Policy: Sort Along Axis · Unity: Sorting Layers, Order in Layer, Sorting Group, Transparency Sort Mode: Custom Axis · Godot: Y Sort Enabled, z_index · Web: PixiJS zIndex with sortableChildren
