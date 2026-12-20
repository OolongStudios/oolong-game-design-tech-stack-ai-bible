---
type: technique
engines: [unreal]
layer: [networking]
aliases: [Replication, UE Replication]
combos: ["[[Server Authority]]", "[[Client-Side Prediction]]", "[[Unreal Engine 5]]"]
---
Unreal's built-in, server-authoritative networking: the server copies (replicates) actors and their marked properties to clients, and code calls RPCs across the network.
**Use:** any multiplayer Unreal game
**Not for:** huge simulations with thousands of moving objects → Iris replication or custom networking
**Settings:** bReplicates on the actor · UPROPERTY(Replicated) or ReplicatedUsing=OnRep_ for properties · UFUNCTION(Server), (Client) or (NetMulticast) for RPCs · test with Play As Listen Server and several clients
