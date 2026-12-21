---
type: keywords
engines: [unreal]
layer: [rendering, lighting, build]
aliases: [UE5 Keywords, Unreal Keywords]
combos: ["[[Unreal Engine 5]]", "[[Nanite]]", "[[Lumen]]", "[[Blueprints]]"]
---
Keyword sheet for Unreal Engine 5 (5.8 and 5.9), 3D and 2D, for prompts and planning: https://dev.epicgames.com/documentation/en-us/unreal-engine

**3D · Pipeline, geometry and worlds**
See: [[LOD and HLOD]] · [[World Streaming]] · [[Unit Scale]] · [[Import Collision Shapes]] · [[Graphics APIs]]
- DirectX 12 / Vulkan / Metal (RHI backends)
- [[Nanite]] (LOD-less micropolygon cluster rendering)
- Nanite Tessellation (displacement maps tessellated by Nanite)
- Nanite Foliage (modeled leaf clusters, no alpha-card overdraw)
- Nanite Skeletal Meshes (virtualized skinned character geometry)
- Mesh Terrain (5.8, experimental: mesh-based terrain with overhangs, tunnels and floating islands)
- Procedural Vegetation Editor (5.8, experimental: grows Nanite-ready vegetation)
- PCG Framework (procedural content generation graphs)
- World Partition + OFPA (One File Per Actor streaming grid)
- HLOD (Hierarchical Level of Detail distant proxies)
- 1 uu = 1 cm (Unreal unit scale)
- UCX_ / UBX_ / USP_ (convex, box, sphere collision mesh prefixes)
- PSO Precaching (avoids shader compilation hitches)

**3D · Lighting, GI and shadows**
See: [[Global Illumination]] · [[Shadow Maps]] · [[Volumetric Fog]]
- [[Lumen]] Global Illumination (real-time multi-bounce GI)
- Lumen Lite (5.8: faster Lumen mode using irradiance fields with probe occlusion)
- Lumen Surface Cache (mesh cards storing indirect diffuse)
- Lumen Reflections, Hit Lighting (ray-traced specular reflections)
- MegaLights (production-ready in 5.8: hundreds of shadowed dynamic lights)
- Virtual Shadow Maps, VSM (16K virtual page-table shadows)
- Ray-Traced Shadows / RTAO (hardware ray-traced shadows and AO)
- Volumetric Lightmap (indirect light grid for moving objects)
- Exponential Height Fog + Volumetric Cloud (atmosphere)

**3D · Materials, shaders and post**
See: [[Shader Languages]] · [[ORM Channel Packing]] · [[Normal Maps]] · [[Decals]] · [[Upscaling and Anti-Aliasing]] · [[Tone Mapping]]
- Substrate (multi-layer slab-based material framework)
- Toon Shader (5.8, experimental: stylized shading model on Substrate)
- Substrate Clear Coat / SSS / Glint (layered coats, skin, microflakes)
- ORM channel packing (R = AO, G = Roughness, B = Metallic)
- Runtime Virtual Texturing, RVT (terrain blending and large-texture streaming)
- DBuffer Decals (projected surface detail before the base pass)
- De-lit albedo (no baked shadows in base color)
- Accumulation Depth of Field (5.8: film-style real-time depth of field)
- TSR (Temporal Super Resolution upscaling and AA)
- ACEScg / AgX (wide-gamut filmic color)

**2D · Paper2D and PaperZD**
See: [[Pixel Art Setup]] · [[Sprite Animation]] · [[2D Lighting]] · [[2D Draw Order]] · [[TileMapLayer]]
- Paper2D (built-in 2D sprite and tile map plugin)
- PaperZD (2D animation state machines, notifies, montages)
- PaperSpriteComponent (static sprite quad)
- PaperFlipbookComponent (frame-by-frame sprite animation)
- PaperTileMapComponent + PaperTileSet (2D grid layers and tile definitions)
- PPU (pixels per Unreal unit)
- OrthoWidth (orthographic camera size)
- Masked / Translucent Unlit Sprite Material (flat 2D shading)
- Lit Sprite Material (normal-mapped, lit sprites for HD-2D)
- Nearest texture filtering (crisp pixel art)
- Translucency Sort Policy: Sort Along Axis (depth layering order)
- Shrink-wrapped / Polygon / Box sprite collision
- Constrain to Plane (lock movement to a 2D plane)
- Sprite Sockets (attach points for VFX and weapons)

**AI tooling**
- MCP plugin (5.8, experimental: lets an LLM read and change Blueprints, assets, levels, materials and meshes)
