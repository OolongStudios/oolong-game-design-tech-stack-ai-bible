---
type: file-format
engines: [unity]
layer: [data]
ai-access: mixed
aliases: [.unity, .prefab, Unity YAML]
combos: ["[[Unity]]", "[[Prefabs]]", "[[meta files]]"]
---
Unity scenes (.unity), prefabs (.prefab) and many assets (.asset, .mat) saved as YAML text when Asset Serialization is set to Force Text.
**Use:** every Unity project that uses version control or AI help
**Not for:** hand-writing big scenes from scratch: let the editor or [[Unity MCP]] create them
**AI view:** text, but long and machine-shaped: objects point at each other by fileID numbers and at assets by GUIDs from [[meta files]], so an AI can tweak values safely but should not invent references
