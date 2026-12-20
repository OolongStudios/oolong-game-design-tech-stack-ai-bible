---
type: technique
engines: [unity]
layer: [rendering]
aliases: [URP, HDRP, Render Pipeline]
combos: ["[[Unity]]", "[[Global Illumination]]"]
---
Unity's two render pipelines: URP (Universal) for every platform and good speed, HDRP (High Definition) for high-end PC and console visuals.
**Use:** URP by default, including mobile, Switch and stylized games; HDRP only for high-fidelity PC or console projects
**Not for:** switching late: materials and shaders don't carry over between pipelines without conversion
**In each engine:** Unity only. Godot's nearest choice is its renderers (Forward+, Mobile, Compatibility); Unreal has one renderer with scalability settings
