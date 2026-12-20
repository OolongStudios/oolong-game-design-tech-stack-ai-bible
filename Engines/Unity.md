---
type: engine
engines: [unity]
layer: [rendering, scripting, editor]
ai-access: mixed
aliases: [Unity 6]
combos: ["[[C#]]", "[[Prefabs]]", "[[Unity YAML Scenes]]", "[[meta files]]", "[[Unity MCP]]", "[[URP vs HDRP]]", "[[Photon]]", "[[Netcode for GameObjects]]"]
---
Unity Technologies' 2D and 3D engine: [[C#]] scripts on GameObjects, [[Prefabs]] for reusable objects, and a choice of render pipelines ([[URP vs HDRP]]).
**Use:** 2D or 3D across PC, mobile and consoles; mid-size teams; projects that lean on the Asset Store
**Not for:** top-end fidelity → [[Unreal Engine 5]]; a fully text-first AI workflow → [[Godot 4]]
**AI view:** mixed. C# is plain text; scenes and prefabs can be saved as text ([[Unity YAML Scenes]]) but are long and linked by GUIDs in [[meta files]]; many imported assets are binary. [[Unity MCP]] lets an AI agent work inside the editor
**Settings:** Project Settings > Editor > Asset Serialization: Force Text · Version Control: Visible Meta Files · commit .meta files with their assets
