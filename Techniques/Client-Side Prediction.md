---
type: technique
engines: [any]
layer: [networking]
aliases: [Prediction, Reconciliation]
combos: ["[[Server Authority]]", "[[Unreal Replication]]"]
---
The client moves its own player at once and corrects when the server answers, so controls feel instant: https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html
**Use:** with [[Server Authority]] for movement and shooting
**In each engine:** [[Unreal Engine 5|Unreal]]: built into the Character Movement Component · [[Unity]]: built into [[Photon]] Fusion, by hand in [[Netcode for GameObjects]] · [[Godot 4|Godot]]: by hand
