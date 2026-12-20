---
type: technique
engines: [web]
layer: [rendering]
aliases: [WebGL 2]
combos: ["[[WebGPU]]", "[[Canvas]]", "[[Three.js]]"]
---
The browser's GPU drawing API (based on OpenGL ES), supported everywhere; used by [[Three.js]], [[PixiJS]] and engine web exports.
**Use:** any 3D or fast 2D in the browser today
**Not for:** compute-heavy work or new projects that can require modern browsers → [[WebGPU]]
**In each engine:** Web: directly or through a library · Unity and Godot web exports render with WebGL 2
