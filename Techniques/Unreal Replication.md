---
type: technique
engines: [unreal]
layer: [networking]
aliases: [Replication, UE Replication]
combos: ["[[Server Authority]]", "[[Client-Side Prediction]]", "[[Unreal Engine 5]]"]
---
Unreal's built-in server-authoritative networking: replicated actors, properties and RPCs: https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine
**Use:** any multiplayer Unreal game
**In each engine:** [[Unreal Engine 5|Unreal]]: UPROPERTY(Replicated), UFUNCTION(Server), (Client), (NetMulticast)
