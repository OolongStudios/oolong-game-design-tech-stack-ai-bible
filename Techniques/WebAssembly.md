---
type: technique
engines: [web]
layer: [build]
aliases: [WASM]
combos: ["[[HTML5 Web Games]]", "[[WebGL]]"]
---
A compact binary code format browsers run at near-native speed; how compiled engines and C++, C# or Rust code run on the web.
**Use:** web exports from Unity and Godot; porting native code to the browser
**Not for:** small hand-written web games → plain [[JavaScript]]
**In each engine:** Unity: Web builds compile to WebAssembly · Godot: web export runs the engine as WebAssembly · Unreal: no official web export in UE5
