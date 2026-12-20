---
type: technique
engines: [godot]
layer: [networking]
aliases: [Godot Multiplayer, Godot Networking]
combos: ["[[Listen Server vs Dedicated Server]]", "[[Server Authority]]"]
---
Godot's built-in multiplayer API: a multiplayer peer (ENet by default, also WebSocket and WebRTC) with @rpc functions, multiplayer authority per node, and MultiplayerSpawner and MultiplayerSynchronizer nodes.
**Use:** most Godot multiplayer, usually with one player hosting ([[Listen Server vs Dedicated Server]])
**Not for:** prediction or lag compensation out of the box: write [[Client-Side Prediction]] yourself
**Settings:** ENetMultiplayerPeer.create_server(port) on the host, create_client(address, port) on others · set multiplayer authority on each player's node · Steam networking through the GodotSteam add-on
