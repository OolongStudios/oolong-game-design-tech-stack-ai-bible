---
type: technique
engines: [unity]
layer: [networking]
aliases: [Photon Fusion, PUN, Photon Quantum]
combos: ["[[Netcode for GameObjects]]", "[[Client-Side Prediction]]"]
---
Exit Games' hosted networking for Unity: Fusion (server, host or shared mode, with prediction), PUN 2 (older and simpler) and Quantum (deterministic, rollback).
**Use:** Unity multiplayer without running your own servers; Fusion for action games
**Not for:** projects that can't depend on a paid cloud service at scale → [[Netcode for GameObjects]]
**In each engine:** Unity mainly (Photon also has SDKs for other platforms) · Unreal: [[Unreal Replication]] · Godot: [[Godot High-Level Multiplayer]]
