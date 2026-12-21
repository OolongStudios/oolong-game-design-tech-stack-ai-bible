---
type: technique
engines: [unreal, unity, godot, web]
layer: [data, build]
aliases: [Level Streaming, World Partition, Open World Streaming]
---
Loading and unloading parts of a big world as the player moves, useful for open worlds: https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine
**Use:** worlds too big to keep in memory at once
**In each engine:** [[Unreal Engine 5|Unreal]]: World Partition + One File Per Actor, HLOD · [[Unity]]: additive scenes, Addressables, APV Disk Streaming for lighting · [[Godot 4|Godot]]: no built-in system; load scenes in the background with ResourceLoader · [[HTML5 Web Games|Web]]: lazy-load .glb chunks
