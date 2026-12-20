---
type: technique
engines: [any]
layer: [networking]
aliases: [Server-Authoritative, Authoritative Server]
combos: ["[[Client-Side Prediction]]", "[[Listen Server vs Dedicated Server]]"]
---
The server decides what really happens (positions, hits, scores); clients send inputs and show the server's result.
**Use:** any online game where cheating or disagreement matters
**Not for:** small co-op among friends where trust is fine and simplicity wins → client authority
**In each engine:** Unreal: built in ([[Unreal Replication]]) · Unity: [[Netcode for GameObjects]] is server-authoritative by default; [[Photon]] Fusion has server, host and shared modes · Godot: decide per node with multiplayer authority ([[Godot High-Level Multiplayer]])
