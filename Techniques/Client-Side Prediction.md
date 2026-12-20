---
type: technique
engines: [any]
layer: [networking]
aliases: [Prediction, Reconciliation]
combos: ["[[Server Authority]]", "[[Unreal Replication]]"]
---
A client moves its own player at once from its inputs, then corrects (reconciles) when the server's answer arrives, so controls feel instant despite lag.
**Use:** with [[Server Authority]] for anything the player controls directly: movement, shooting
**Not for:** turn-based games or objects the player doesn't control (smooth those with interpolation instead)
**In each engine:** Unreal: the Character Movement Component predicts movement out of the box · Unity: [[Photon]] Fusion has prediction built in; [[Netcode for GameObjects]] needs it written by hand · Godot: write it yourself on top of [[Godot High-Level Multiplayer]]
