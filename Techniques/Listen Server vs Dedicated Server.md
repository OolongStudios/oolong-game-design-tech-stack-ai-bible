---
type: technique
engines: [any]
layer: [networking]
aliases: [Listen Server, Dedicated Server, Player-Hosted Server, Host Mode]
combos: ["[[Server Authority]]"]
---
Listen server: one player's game is also the server. Dedicated server: a separate headless program hosts the match.
**Use:** listen server for co-op and small groups (no server costs); dedicated for competitive games and big player counts
**Not for:** games that need no shared state → peer-to-peer or async
**In each engine:** Unreal: both built in (dedicated needs a source build of the engine) · Unity: host mode or a server build, with Unity Relay to get through home routers · Godot: one player hosts with ENet, or run the game headless (`--headless`) as a dedicated server
