---
type: engine
engines: [godot]
layer: [rendering, scripting, data, editor]
ai-access: text
aliases: [Godot]
combos: ["[[GDScript]]", "[[Godot Scene Tree]]", "[[tscn]]", "[[tres vs res]]", "[[TileMapLayer]]", "[[Godot High-Level Multiplayer]]", "[[Blender in Game Engines]]"]
---
Free, open-source 2D and 3D engine where everything is a node in the [[Godot Scene Tree]], scripted mostly in [[GDScript]].
**Use:** 2D and stylized 3D; small teams; projects an AI should build and edit straight from the files
**Not for:** top-end photoreal 3D → [[Unreal Engine 5]]
**AI view:** the easiest of the big engines for an AI. Scenes ([[tscn]]), resources ([[tres vs res]]) and project.godot are short, readable text, and GDScript is plain text, so an AI can read, diff and write almost the whole project without opening the editor
**Settings:** save resources as .tres, not .res · keep settings in exported variables and .tres resources so they can be edited as text
