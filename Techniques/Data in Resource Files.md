---
type: technique
engines: [godot]
layer: [data]
aliases: [Data-Driven Design, Tuning Data, Catalog Resources]
combos: ["[[tres vs res]]", "[[Godot 4]]", "[[Netcode per Game]]"]
---
Every price, speed and setting lives in a `.tres` file with a typed script behind it, so the game is tuned without touching code: https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
**Use:** shop items, enemies, stages, balance, anything you'd want to change while playtesting
**Not for:** purely technical constants such as layer bits and shader maths: keep those in code
**Settings:** one resource per item in one folder · the game lists the folder, so a new file is a new item with no list to update · **the file name is the ID** in saves and over the network, so renaming a released file loses saved copies

- Declare the fields once with `@export` in a small Resource script; extend it for items that need more.
- Point at an item's scene by its path (a String) when that scene points back at the resource. Direct references both ways make a load cycle.
- Never rename an ID that players have saved, such as an achievement's.
**Proven in:** ArcadeTogether, SidewalkSweeper, ArmyDragonCommander
