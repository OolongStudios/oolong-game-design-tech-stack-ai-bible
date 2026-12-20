---
type: technique
engines: [unity]
layer: [data, editor]
aliases: [Prefab, Prefab Variant]
combos: ["[[Unity]]", "[[Unity YAML Scenes]]", "[[Godot Scene Tree]]"]
---
Unity's reusable GameObject templates: build an object once, place copies, and changes to the prefab update every copy, with per-copy overrides and nested or variant prefabs.
**Use:** anything placed more than once: enemies, pickups, props, UI pieces
**Not for:** one-off objects in a single scene
**In each engine:** Unity: prefabs (.prefab, [[Unity YAML Scenes]]) · Godot: any saved scene instanced into another ([[Godot Scene Tree]]) · Unreal: Blueprint classes, Level Instances and Packed Level Actors
