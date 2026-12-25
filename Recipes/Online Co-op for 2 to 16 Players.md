---
type: recipe
engines: [unreal, unity, godot]
layer: [networking]
aliases: [Co-op Multiplayer]
---
Small online co-op where friends join one host, with controls that feel instant.
**Use:** [[Listen Server vs Dedicated Server]] · [[Server Authority]] · [[Client-Side Prediction]] · [[Unreal Replication]] · [[Photon]] · [[Netcode for GameObjects]] · [[Godot High-Level Multiplayer]] · [[Netcode per Game]]
**Settings:** one player hosts · the host is the authority · predict the local player, interpolate the rest · use the engine's own system first (Unreal: Replication; Unity: Netcode for GameObjects or Photon Fusion; Godot: high-level multiplayer with ENet)
