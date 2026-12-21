---
type: keywords
engines: [any]
layer: [art, animation]
aliases: [Blender 5.2 Keywords]
combos: ["[[Blender]]", "[[Blender in Game Engines]]", "[[Cascadeur]]"]
---
Keyword sheet for Blender 5.2 LTS: 3D asset authoring and export, and Grease Pencil 2D: https://docs.blender.org/api/current/index.html

**3D · Authoring and export**
See: [[Blender in Game Engines]] · [[Unit Scale]] · [[Normal Maps]] · [[ORM Channel Packing]] · [[Import Collision Shapes]] · [[Shader Languages]]
- Quad topology, subdivision-ready (no n-gons, clean edge loops)
- Watertight manifold mesh (no holes or flipped normals)
- Weighted Normals / Bevel Weights (hard-surface shading without high poly)
- Geometry Nodes (procedural scatter, cables, modular assembly)
- Applied transforms (scale 1, rotation 0)
- MikkTSpace tangent space (normal maps that match across engines)
- High-to-low poly cage bake (clean normal and AO bakes)
- UDIM tiles (multi-tile UVs for hero assets)
- ORM channel packing (sRGB albedo and emissive; linear roughness, metal, AO, normal)
- 16-bit PNG / OpenEXR (banding-free height, displacement, normals)
- Cycles / EEVEE (path-traced and real-time renderers)
- glTF 2.0 / FBX / OpenUSD (export formats; see [[Blender in Game Engines]])
- MaterialX (engine-agnostic shader graphs)
- Max 4 bone influences per vertex (GPU skinning limit in many engines)
- T-pose / A-pose bind pose + ARKit 52 shape keys (rigs and face blendshapes)
- VAT, Vertex Animation Textures (baked cloth, fluid, destruction)

**2D · Grease Pencil 3**
See: [[Sprite Animation]]
- Grease Pencil 3 (stroke and fill drawing in 3D space)
- Delaunay fill solver (5.2: fills without gaps)
- Bézier / NURBS / Catmull-Rom curves (5.2: curve stroke types)
- Dots and squares material rendering (5.2)
- Textured brushes
- Line Art modifier (3D silhouettes and creases as ink lines)
- Modifier stack: Time Offset, Thickness, Noise, Build, Opacity
- Layers and layer groups (with holdout and self-overlap control)
- Drawing planes in 3D (2D layers with camera parallax)
- Onion skinning + stroke interpolation (in-betweens)
- Lights and world lighting on strokes
- SVG / PDF import and export (vector interchange)
