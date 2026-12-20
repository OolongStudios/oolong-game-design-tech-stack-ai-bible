---
type: technique
engines: [web]
layer: [rendering]
aliases: [Web GPU]
combos: ["[[WebGL]]", "[[Three.js]]"]
---
The newer browser GPU API, closer to Vulkan, Metal and Direct3D 12, with compute shaders.
**Use:** heavy rendering or GPU compute in the browser when the target browsers support it
**Not for:** the widest reach on older devices → [[WebGL]]
**In each engine:** Web: Three.js and others have WebGPU renderers · Unity has WebGPU support in newer versions (check the version's docs)
