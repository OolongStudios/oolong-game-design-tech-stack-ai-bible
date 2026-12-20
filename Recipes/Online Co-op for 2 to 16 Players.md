---
type: recipe
engines: [unreal, unity, godot]
layer: [networking]
aliases: [Co-op Multiplayer]
---
Small online co-op where friends join one host, with controls that feel instant.
**Use:** [[Listen Server vs Dedicated Server]] · [[Server Authority]] · [[Client-Side Prediction]] · [[Unreal Replication]] · [[Photon]] · [[Netcode for GameObjects]] · [[Godot High-Level Multiplayer]]
**Settings:** one player hosts (listen server) · the host is the authority for shared state · predict only the local player's movement · interpolate everyone else · pick the engine's own system first (Unreal: Replication; Unity: Netcode for GameObjects, or Photon Fusion for fast action; Godot: high-level multiplayer with ENet)
