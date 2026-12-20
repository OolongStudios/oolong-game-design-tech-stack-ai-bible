---
type: file-format
engines: [unity]
layer: [data]
ai-access: mixed
aliases: [.unity, .prefab, Unity YAML]
combos: ["[[Unity]]", "[[Prefabs]]", "[[meta files]]"]
---
Unity scenes, prefabs and assets saved as YAML text (Force Text): https://docs.unity3d.com/Manual/TextSceneFormat.html
**Use:** every Unity project with version control or AI help
**AI view:** text, but objects point to each other by IDs and GUIDs; an AI can change values but shouldn't invent references
