---
type: engine
engines: [unreal]
layer: [rendering, lighting, scripting, editor]
ai-access: binary
aliases: [Unreal, UE5]
---
Epic's 3D engine for the highest visual fidelity and big worlds; this page covers Unreal Engine 5.8 and 5.9: https://dev.epicgames.com/documentation/en-us/unreal-engine
**Use:** high-end 3D and big worlds
**AI view:** hard for AI: levels, assets and Blueprints are binary .uasset files; only C++ is text. An experimental MCP plugin (5.8) lets an AI work in the editor; Unreal Engine 6 moves gameplay to Verse

## Code and project files
- [[Unreal C++]]: the only text-based gameplay code
- [[Blueprints]]: visual scripting, saved as binary assets
- [[Verse]]: UEFN today, Unreal Engine 6 gameplay next
- [[uasset]]: the binary file behind every level and asset
- [[Unit Scale|1 uu = 1 cm]]: Unreal units are centimeters
- [[Blender in Game Engines|FBX · glTF · USD import]]: no .blend import

## Geometry and worlds
- [[Nanite]]: LOD-less micropolygon rendering, with Nanite Tessellation, Nanite Foliage and Nanite Skeletal Meshes
- **Mesh Terrain**: mesh-based terrain with overhangs, tunnels and floating islands (5.8, experimental)
- **Procedural Vegetation Editor**: grows Nanite-ready vegetation (5.8, experimental)
- **PCG Framework**: procedural content generation graphs
- [[World Streaming|World Partition + OFPA]]: streaming grid with One File Per Actor
- [[LOD and HLOD|HLOD]]: distant proxies for streamed-out cells
- [[GPU Instancing and Batching|Instanced Static Mesh / HISM]]: instancing outside Nanite
- [[Occlusion Culling]]: on by default, with Nanite's own culling

## Rendering and performance
- [[Graphics APIs|DirectX 12 / Vulkan / Metal]]: RHI backends
- **PSO Precaching**: avoids shader-compile hitches
- [[Upscaling and Anti-Aliasing|TSR]]: Temporal Super Resolution, upscaling and AA
- **Scalability settings**: one renderer, scaled per platform (no pipeline choice)

## Lighting and shadows
- [[Lumen]]: real-time multi-bounce GI, with Lumen Lite (5.8: irradiance fields with probe occlusion), the Surface Cache, and Hit Lighting reflections
- **MegaLights**: hundreds of shadowed dynamic lights (production-ready in 5.8)
- [[Shadow Maps|Virtual Shadow Maps (VSM)]]: 16K virtual page-table shadows; ray-traced shadows and RTAO on supported hardware
- [[Global Illumination|Volumetric Lightmap]]: baked indirect light for moving objects
- [[Volumetric Fog|Exponential Height Fog · Local Fog Volumes · Volumetric Cloud]]: atmosphere

## Materials, shaders and post
- [[Shader Languages|Material Editor · Substrate]]: node materials on the slab-based Substrate framework; HLSL in Custom nodes
- **Substrate Clear Coat / SSS / Glint**: layered coats, skin, microflakes
- **Toon Shader**: stylized shading on Substrate (5.8, experimental)
- [[ORM Channel Packing|ORM]]: R = AO, G = Roughness, B = Metallic
- [[Normal Maps]]: DirectX-style (green down); flip the green channel for maps from other tools
- **Runtime Virtual Texturing (RVT)**: terrain blending and large-texture streaming
- [[Decals|DBuffer Decals]]: projected detail before the base pass
- **De-lit albedo**: no baked shadows in base color
- **Accumulation Depth of Field**: film-style real-time depth of field (5.8)
- [[Tone Mapping|Filmic tonemapper]]: ACES-based, with ACEScg / AgX wide-gamut color

## 2D (Paper2D and PaperZD)
- **Paper2D**: built-in sprite and tile map plugin, little used for big 2D games
- [[Sprite Animation|PaperFlipbook + PaperZD]]: frame animation with state machines, notifies and montages
- **PaperSpriteComponent**: a static sprite quad
- [[TileMapLayer|PaperTileMapComponent + PaperTileSet]]: 2D grid layers and tile definitions
- [[Pixel Art Setup|Nearest filtering · PPU · OrthoWidth]]: crisp pixel art, pixels per unit, orthographic camera size
- **Masked / Translucent Unlit Sprite Material**: flat 2D shading
- [[2D Lighting|Lit Sprite Material]]: normal-mapped sprites lit by Lumen, for HD-2D
- [[2D Draw Order|Translucency Sort Policy: Sort Along Axis]]: depth layering
- **Sprite collision**: shrink-wrapped, polygon or box
- **Constrain to Plane**: lock movement to a 2D plane
- **Sprite Sockets**: attach points for VFX and weapons

## Physics and import
- [[Physics Engines|Chaos]]: physics and destruction
- [[Import Collision Shapes|UCX_ / UBX_ / USP_]]: convex, box and sphere collision from mesh name prefixes

## Multiplayer
- [[Unreal Replication]]: built-in, server-authoritative replication
- [[Listen Server vs Dedicated Server|Listen or dedicated server]]: both built in
- [[Client-Side Prediction]]: built into the Character Movement Component

## AI tooling
- **MCP plugin**: lets an AI read and change Blueprints, assets, levels, materials and meshes (5.8, experimental)

## Docs
- [[Unreal Engine Docs]] · [[The Road to UE 6]]
