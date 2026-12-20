---
type: technique
engines: [web]
layer: [ui]
aliases: [ReactJS, react-three-fiber, R3F]
combos: ["[[Three.js]]", "[[Canvas]]"]
---
A JavaScript library for building page UI from components; it updates only the parts of the page that changed, so the UI refreshes fast.
**Use:** menus, HUDs and tools around a web game; react-three-fiber writes [[Three.js]] scenes as React components
**Not for:** the per-frame game loop itself → draw in a [[Canvas]] with requestAnimationFrame
**In each engine:** Web only
