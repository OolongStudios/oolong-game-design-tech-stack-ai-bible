---
type: engine
engines: [web]
layer: [rendering, scripting]
ai-access: text
aliases: [Web Games, Browser Games, HTML Games]
combos: ["[[Canvas]]", "[[WebGL]]", "[[WebGPU]]", "[[WebAssembly]]", "[[Three.js]]", "[[PixiJS]]", "[[React]]", "[[JavaScript]]"]
---
Games that run in a web browser: HTML and [[JavaScript]] drawing to a [[Canvas]] with its 2D API, [[WebGL]] or [[WebGPU]], often through a library like [[Three.js]] or [[PixiJS]].
**Use:** fast prototypes (an AI can write a whole game in one HTML file), game jams, anything shared by a link
**Not for:** big 3D games with heavy assets → an engine with a web export ([[WebAssembly]])
**AI view:** all text. One HTML file can hold the whole game, and it runs by opening the file; nothing to compile or import
**Settings:** one file for prototypes · requestAnimationFrame for the game loop · scale the canvas by devicePixelRatio for sharp pixels
