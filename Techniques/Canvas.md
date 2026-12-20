---
type: technique
engines: [web]
layer: [rendering]
aliases: [HTML Canvas, Canvas 2D]
combos: ["[[WebGL]]", "[[HTML5 Web Games]]"]
---
The HTML <canvas> element: a drawing surface on a web page, drawn with the 2D API, [[WebGL]] or [[WebGPU]].
**Use:** every browser game draws into one (or a few stacked) canvases
**Not for:** menus and text-heavy UI → regular HTML elements on top, often built with [[React]]
**In each engine:** Web only; Unity, Godot and Unreal web exports also draw into a canvas
