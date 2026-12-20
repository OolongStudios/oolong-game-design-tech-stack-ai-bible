---
type: technique
engines: [godot]
layer: [data, editor]
aliases: [Scene Tree, Node Tree]
combos: ["[[Godot 4]]", "[[tscn]]", "[[Prefabs]]"]
---
Godot's structure: a game is a tree of nodes, a scene is a saved branch of that tree, and scenes are instanced inside other scenes.
**Use:** everything in Godot: a player, a room and a whole level are all scenes
**Not for:** huge numbers of identical objects (bullets, grass) → MultiMesh or the servers API
**In each engine:** Godot: scenes as [[tscn]] text files · Unity's nearest idea is [[Prefabs]] · Unreal's is Actors with Components and Blueprint classes
