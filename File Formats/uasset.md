---
type: file-format
engines: [unreal]
layer: [data]
ai-access: binary
aliases: [.uasset, .umap]
combos: ["[[Unreal Engine 5]]", "[[Blueprints]]"]
---
Unreal's binary package format for every asset: meshes, materials, [[Blueprints]], data tables; levels use .umap.
**Use:** everything inside an Unreal project's Content folder
**Not for:** source art (keep .blend, .fbx or textures outside Content and import them)
**AI view:** binary, can't be read, diffed or merged from the files; an AI has to work through the editor (Python editor scripting, and MCP in Unreal Engine 6) or through C++
