---
type: technique
engines: [godot]
layer: [networking]
aliases: [Netcode Modes, Rollback, Rollback Netcode, Host Only]
combos: ["[[Client-Side Prediction]]", "[[Server Authority]]", "[[Godot High-Level Multiplayer]]", "[[Data in Resource Files]]"]
---
Picking host-only, predicted or rollback netcode separately for each game or minigame, as a setting in its data file: https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html
**Use:** friend-hosted games where some parts need quicker answers than others

| Mode | How it works | Pick it for |
|---|---|---|
| Host only | the host runs it; you see your move when the host answers | turn-like games, or where only one moment matters |
| Predicted | the host runs it; your own moves show at once and get corrected | the default |
| Rollback | both PCs run it and send only inputs; a late input rewinds and replays | two-player duels: fighting games, air hockey |

**Settings:** keep everything that matters in one `state` dictionary of plain data, never Nodes · the host sends it about 30 times a second to players within 16 m and twice a second to everyone else · compress states over 256 bytes · packed arrays for long lists; remove finished objects

- **Prediction replays the game step** several times per update, so that step may change only `state`: no nodes, files or sounds. Clients set nodes from `state` afterwards.
- **Rollback needs a deterministic step:** whole numbers, a fixed tick and seeded random numbers. Godot's physics can't be rolled back, so those games need their own small physics.
- **Reaction games:** each PC times its own player from the frame it showed the signal, so lag adds to nobody's time.
- Test with fake lag, loss and jitter (80 ms, 5%), and fail on any difference between the two copies.
**Proven in:** ArcadeTogether
