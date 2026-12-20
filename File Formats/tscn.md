---
type: file-format
engines: [godot]
layer: [data]
ai-access: text
aliases: [.tscn, Godot Scene File]
combos: ["[[Godot Scene Tree]]", "[[tres vs res]]"]
---
Godot's text scene format: a short list of nodes, their properties and the resources they use.
**Use:** every Godot scene; prefer it over binary .scn
**Not for:** settings shared by many scenes → [[tres vs res]]
**AI view:** readable and diffable; an AI can add nodes, change properties and wire signals by editing the file directly
