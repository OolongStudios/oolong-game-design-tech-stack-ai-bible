---
type: engine
engines: [unreal]
layer: [rendering, lighting, scripting, editor]
ai-access: binary
aliases: [Unreal, UE5]
combos: ["[[Nanite]]", "[[Lumen]]", "[[Blueprints]]", "[[Unreal C++]]", "[[Verse]]", "[[Unreal Replication]]", "[[uasset]]"]
---
Epic's 3D engine, built for the highest visual fidelity: [[Nanite]] geometry and [[Lumen]] lighting, with gameplay in [[Unreal C++]] and [[Blueprints]].
**Use:** high-end 3D where looks matter most; big worlds; teams that work by hand in the editor
**Not for:** a game an AI should build and edit from the files → [[Godot 4]]; small 2D or browser games → [[HTML5 Web Games]]
**AI view:** the hardest of the big engines for an AI today. Levels, assets and [[Blueprints]] live in binary [[uasset]] files an AI can't read or diff; only C++ source is text, and much of the setup sits in Blueprint subclasses and editor settings
**Coming:** Unreal Engine 6 merges UE5 and UEFN, moves gameplay programming to [[Verse]], keeps Blueprints only in early versions before deprecating them, and exposes engine features over MCP; early access is targeted for the end of 2027 (Epic, State of Unreal, June 2026)
