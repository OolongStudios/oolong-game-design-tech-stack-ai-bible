---
type: engine
engines: [unity]
layer: [rendering, lighting, scripting, editor]
ai-access: mixed
aliases: [Unity 6, Unity 6.7]
---
2D and 3D engine scripted in C#, for PC, mobile and consoles; this page covers Unity 6.7 LTS with URP: https://docs.unity3d.com/Manual/index.html
**Use:** 2D or 3D games for PC, mobile and consoles
**AI view:** mixed: C# is text; scenes and prefabs are long YAML files tied together by GUIDs in .meta files; Unity MCP lets an AI work in the editor
**Settings:** Asset Serialization: Force Text · Visible Meta Files · URP (Built-In Render Pipeline is deprecated since 6.5; HDRP gets no new features)

## Code and project files
- [[CSharp|C#]]: all gameplay code
- [[Prefabs]]: reusable object templates, with Prefab Variants
- [[Unity YAML Scenes]]: .unity scenes and .prefab files saved as text
- [[meta files]]: the GUID beside every asset that links it to everything else
- [[Unit Scale|1 unit = 1 m]]
- [[Blender in Game Engines|.blend import]]: needs Blender installed; FBX and glTF also import

## Render pipeline and performance
- [[URP vs HDRP|URP]]: Universal Render Pipeline, the one Unity is adding features to
- **Forward+ / Deferred+**: clustered forward and deferred paths, no per-object light limit
- **Render Graph**: pass-level management of render targets and resources
- [[Graphics APIs|DirectX 11/12, Vulkan, Metal]]: plus WebGL 2 and WebGPU for web builds
- [[GPU Instancing and Batching|SRP Batcher · GPU Resident Drawer · BatchRendererGroup]]: fewer, cheaper draw calls
- [[Occlusion Culling|GPU Occlusion Culling]]: Hi-Z depth culling, with the GPU Resident Drawer
- [[LOD and HLOD|LOD Group]]: hand-made LOD meshes per object
- [[World Streaming|Additive scenes · Addressables]]: load parts of a big world on demand
- **Mipmap Streaming**: texture mips within a memory budget

## Lighting and shadows
- [[Global Illumination|Surface Cache GI]]: real-time indirect diffuse with no baking (6.7; replaces Enlighten Realtime GI)
- [[Global Illumination|Adaptive Probe Volumes (APV)]]: probe lighting, with Sky Occlusion, Lighting Scenario Blending (time of day) and Disk Streaming
- [[Global Illumination|Progressive GPU Lightmapper]]: baked lightmaps
- [[Shadow Maps|Shadow atlas · cascades · PCF]]: atlas up to 8192, 1 to 4 directional cascades, soft shadows
- [[Shadow Maps|Shadowmask / Distance Shadowmask]]: baked static shadows mixed with real-time ones
- **Light Cookies**: projected, colored light masks
- **Rendering Layers**: choose which lights and decals touch which objects
- **Inverse-square attenuation**: physically based light falloff
- [[Volumetric Fog]]: HDRP only; URP needs a renderer feature or an asset

## Materials, shaders and post
- [[Shader Languages|Shader Graph · HLSL]]: node shaders or code
- **URP Lit / Complex Lit**: the PBR shaders, Complex Lit adds Clear Coat
- [[ORM Channel Packing|Metallic/Smoothness map]]: R = Metallic, A = Smoothness (1 minus roughness), AO as its own map
- [[Normal Maps|Normal and Detail Normal maps]]: OpenGL-style (green up)
- **Parallax / Height Map**: fake depth without extra geometry
- [[Decals|Decal Renderer Feature]]: DBuffer or screen-space decals
- [[Upscaling and Anti-Aliasing|STP]]: Spatial-Temporal Post-processing, upscaling and AA
- [[Tone Mapping|Neutral / ACES]]: on an HDR (RGBA16F) color buffer

## 2D
- **2D Renderer**: URP's 2D pipeline asset, for 2D lights and sorting
- [[TileMapLayer|Grid + Tilemap]]: rectangular, isometric and hex tile layers, painted with the Tile Palette; renderer modes Chunk, Individual, SRP Batch
- **Rule Tile / Animated Tile**: auto-tiling by neighbors, animated tiles
- **SpriteRenderer + Sprite Atlas v2**: sprites batched from sheets
- [[Sprite Animation|Animator + 2D Animation]]: Sprite Skin and PSD Importer for skeletal 2D from layered Photoshop files
- **Sprite Shape**: spline-based 2D terrain
- [[2D Lighting|Light 2D · Shadow Caster 2D]]: Freeform, Sprite, Spot and Global lights; normal maps via Secondary Textures (_NormalMap, _MaskTex)
- [[2D Draw Order|Sorting Layers · Order in Layer · Sorting Group]]: plus Transparency Sort Mode: Custom Axis for Y-sorting
- **Sprite Mask**: show sprites only inside or outside a mask
- [[Pixel Art Setup|Pixel Perfect Camera]]: reference resolution and pixel snapping, with Point filter mode
- [[Physics Engines|TilemapCollider2D + CompositeCollider2D]]: merged 2D collision on Box2D

## Physics and import
- [[Physics Engines|PhysX · Box2D]]: 3D and 2D physics
- [[Import Collision Shapes|Generate Colliders · Mesh Collider]]: collision from imported meshes

## Multiplayer
- [[Netcode for GameObjects]]: Unity's own server-authoritative netcode
- [[Photon]]: Photon Fusion, with [[Client-Side Prediction]] built in
- [[Listen Server vs Dedicated Server|Host mode · server build]]: Unity Relay for players behind home routers

## AI tooling
- [[Unity MCP]]: MCP server in the AI Assistant package, so an AI can work in the editor

## Docs
- [[Unity Manual]]
