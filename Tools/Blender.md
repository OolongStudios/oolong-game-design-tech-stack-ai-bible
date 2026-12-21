---
type: tool
engines: [any]
layer: [art, animation]
ai-access: mixed
aliases: [bpy, Blender 5.2]
---
Free 3D app for modelling, rigging and animation, scriptable with Python (bpy); this page covers Blender 5.2 LTS: https://docs.blender.org/api/current/index.html
**Use:** 3D models, animation and 2D Grease Pencil art for any engine
**AI view:** .blend is binary, but an AI can build and change models with bpy scripts, also headless (`blender --background --python script.py`)

## Into a game engine
- [[Blender in Game Engines]]: Godot and Unity import .blend; Unreal needs FBX, glTF or USD
- **glTF 2.0 / FBX / OpenUSD**: export formats
- [[Unit Scale|Applied transforms]]: work in meters, scale 1, rotation 0 before export
- [[Import Collision Shapes|Collision meshes]]: named by each engine's prefix or suffix rules
- **Max 4 bone influences per vertex**: the GPU skinning limit in many engines

## Modelling
- **Quad topology**: subdivision-ready, no n-gons, clean edge loops
- **Watertight manifold mesh**: no holes or flipped normals
- **Weighted Normals / Bevel Weights**: hard-surface shading without a high-poly model
- **Geometry Nodes**: procedural scatter, cables, modular assembly
- **UDIM tiles**: multi-tile UVs for hero assets

## Textures and baking
- [[Normal Maps|MikkTSpace tangent space]]: normal maps that match across engines
- **High-to-low poly cage bake**: clean normal and AO bakes
- [[ORM Channel Packing|ORM packing]]: albedo and emissive as sRGB; roughness, metal, AO and normal as linear
- **16-bit PNG / OpenEXR**: banding-free height, displacement and normals
- [[Shader Languages|Shader nodes · MaterialX]]: materials, with MaterialX for engine-agnostic graphs
- **Cycles / EEVEE**: path-traced and real-time renderers
- [[Tone Mapping|AgX view transform]]: Blender's default tone mapping

## Rigging and animation
- **T-pose / A-pose bind pose**: rest pose for rigs
- **ARKit 52 shape keys**: face blendshapes
- **VAT (Vertex Animation Textures)**: baked cloth, fluid and destruction
- [[Cascadeur]]: physics-aware character animation, alongside Blender

## 2D (Grease Pencil 3)
- [[Sprite Animation|Grease Pencil 3]]: stroke and fill drawing in 3D space
- **Delaunay fill solver**: fills without gaps (5.2)
- **Bézier / NURBS / Catmull-Rom curves**: curve stroke types (5.2)
- **Dots and squares material rendering** (5.2)
- **Textured brushes**
- **Line Art modifier**: 3D silhouettes and creases as ink lines
- **Modifier stack**: Time Offset, Thickness, Noise, Build, Opacity
- **Layers and layer groups**: with holdout and self-overlap control
- **Drawing planes in 3D**: 2D layers with camera parallax
- **Onion skinning + stroke interpolation**: in-betweens
- **Lights and world lighting on strokes**
- **SVG / PDF import and export**: vector interchange
