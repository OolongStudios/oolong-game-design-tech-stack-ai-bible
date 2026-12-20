---
type: file-format
engines: [godot]
layer: [data]
ai-access: text
aliases: [.tres, .res, Godot Resource]
combos: ["[[Godot 4]]", "[[tscn]]"]
---
Godot resources (materials, data, settings) saved as text (.tres) or binary (.res).
**Use:** .tres for anything an AI or a person should edit: game data, tuning values, item lists, materials
**Not for:** big generated data like baked meshes, where binary .res is smaller
**AI view:** .tres is short text an AI can read and change, so put a game's settings in .tres resources and keep code reading from them
