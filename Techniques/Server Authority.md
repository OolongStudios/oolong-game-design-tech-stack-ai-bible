---
type: technique
engines: [any]
layer: [networking]
aliases: [Server-Authoritative, Authoritative Server]
combos: ["[[Client-Side Prediction]]", "[[Listen Server vs Dedicated Server]]"]
---
The server decides what really happens; clients send inputs and show the result: https://www.gabrielgambetta.com/client-server-game-architecture.html
**Use:** online games where cheating or disagreement matters
**In each engine:** [[Unreal Engine 5|Unreal]]: built in ([[Unreal Replication]]) · [[Unity]]: [[Netcode for GameObjects]], [[Photon]] Fusion · [[Godot 4|Godot]]: multiplayer authority per node ([[Godot High-Level Multiplayer]])
