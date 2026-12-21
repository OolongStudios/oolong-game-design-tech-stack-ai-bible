---
type: technique
engines: [any]
layer: [networking]
aliases: [Listen Server, Dedicated Server, Player-Hosted Server, Host Mode]
combos: ["[[Server Authority]]"]
---
Listen server: one player's game hosts. Dedicated server: a separate headless program hosts: https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine
**Use:** listen for co-op and small groups; dedicated for competitive games and big player counts
**In each engine:** [[Unreal Engine 5|Unreal]]: both built in · [[Unity]]: host mode or a server build, Unity Relay for home routers · [[Godot 4|Godot]]: one player hosts with ENet, or run headless as a server
