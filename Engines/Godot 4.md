---
type: engine
engines: [godot]
layer: [rendering, lighting, scripting, data, editor]
ai-access: text
aliases: [Godot, Godot 4.7]
---
Free, open-source 2D and 3D engine built from a tree of nodes, scripted in GDScript; this page covers Godot 4.6 and 4.7: https://docs.godotengine.org/en/stable/
**Use:** 2D, HD-2D and stylized 3D; projects an AI builds from the files
**AI view:** the most AI-friendly: scenes, resources and scripts are all short, readable text

## Code and project files
- [[GDScript]]: the main scripting language; [[CSharp|C#]] in the .NET build
- [[Godot Scene Tree]]: everything is a tree of nodes; scenes instance other scenes
- [[tscn]]: scenes saved as short text
- [[tres vs res]]: resources as text (.tres) or binary (.res)
- [[Data in Resource Files]]: prices, speeds and settings in .tres, one file per item
- [[Unit Scale|1 unit = 1 m]]: ArrayMesh and glTF 2.0
- [[Blender in Game Engines|.blend import]]: needs Blender's path in Editor Settings

## Renderer and performance
- **Forward+ / Mobile / Compatibility**: the three renderers; Forward+ is clustered forward for desktop, with hundreds of dynamic lights
- [[Graphics APIs|RenderingDevice]]: Vulkan, Direct3D 12 and Metal with SPIR-V shaders; OpenGL / WebGL 2 for Compatibility
- [[GPU vs CPU Work]]: which side is slow, and what to run where
- [[Performance Budget]]: a speed cap per part, checked by a benchmark
- **HDR output**: HDR display output (4.7)
- **Compositor + CompositorEffect**: custom render passes and compute
- [[GPU Instancing and Batching|MultiMeshInstance3D]]: GPU instancing
- [[LOD and HLOD|Automatic mesh LOD + Visibility Ranges]]: distance fade and culling, HLOD
- [[Occlusion Culling|OccluderInstance3D]]: baked CPU occlusion culling
- [[World Streaming|ResourceLoader background loading]]: no built-in streaming system

## Lighting and shadows
- [[Global Illumination|SDFGI]]: real-time signed-distance-field GI for big scenes (Forward+)
- [[Global Illumination|VoxelGI]]: voxel GI for a set area, real-time light changes
- [[Global Illumination|LightmapGI]]: baked lightmaps on the GPU
- **AreaLight3D**: rectangular area lights with soft shadows (4.7)
- [[Shadow Maps|DirectionalLight3D PSSM 4 splits]]: cascaded shadow maps, PCSS-style soft shadows
- **ReflectionProbe**: local box-projected reflections
- [[Volumetric Fog|VolumetricFog + FogVolume]]: volumetric fog and fog boxes

## Materials, shaders and post
- [[Shader Languages|.gdshader / VisualShader]]: GLSL-like shader code or a node graph; inline previews in the text editor (4.7)
- [[ORM Channel Packing|StandardMaterial3D / ORMMaterial3D]]: R = AO, G = Roughness, B = Metallic
- [[Normal Maps]]: OpenGL-style (green up)
- **Clearcoat · Anisotropy · Subsurface Scattering · Backlight · Parallax**: material features
- **SSAO / SSIL / SSR**: screen-space AO, indirect light and reflections
- [[Decals|Decal node]]: projected decals
- [[Upscaling and Anti-Aliasing|TAA + FSR 2.2]]: temporal AA and upscaling
- [[Tone Mapping|ACES / AgX]]: in WorldEnvironment; glow blends before tonemapping since 4.6

## 2D
- [[TileMapLayer]]: one node per tile layer (replaces TileMap), with TileSet + TileSetAtlasSource and Terrains for auto-tiling
- [[Sprite Animation|Sprite2D / AnimatedSprite2D]]: with SpriteFrames, AnimationPlayer and Skeleton2D
- **Polygon2D / Line2D / MultiMeshInstance2D**: vector and instanced 2D
- **canvas_item shaders**: custom 2D shaders
- [[Fast 2D Drawing|_draw() with cached meshes]]: several times faster than draw_circle and draw_arc
- [[2D Lighting|PointLight2D · DirectionalLight2D · LightOccluder2D]]: 2D lights and shadow casters; CanvasTexture for normal maps
- **CanvasGroup**: children blend as one when they overlap
- **CanvasModulate**: global 2D tint, for day and night
- [[2D Draw Order|Y Sort Enabled · z_index]]: top-down depth sorting
- **Parallax2D**: parallax layers (replaces ParallaxBackground)
- **NavigationRegion2D + NavigationPolygon**: 2D pathfinding
- [[Pixel Art Setup|Texture Filter: Nearest + Snap 2D Transforms to Pixel]]: crisp pixel art, with the viewport stretch mode

## Physics, animation and import
- [[Physics Engines|Jolt]]: default 3D physics for new projects since 4.6; Godot Physics in 2D
- **IKModifier3D**: built-in 3D IK with TwoBoneIK3D, FABRIK3D, CCDIK3D (4.6)
- [[Import Collision Shapes|-col / -colonly]]: collision from mesh name suffixes

## Multiplayer
- [[Godot High-Level Multiplayer]]: ENetMultiplayerPeer, per-node multiplayer authority, GodotSteam for Steam
- [[Listen Server vs Dedicated Server|Host or headless server]]: one player hosts, or run headless
- [[Client-Side Prediction]]: written by hand
- [[Netcode per Game]]: host only, predicted or rollback, chosen per game

## AI tooling
- [[Godot Headless]]: load, test, import and export with no window
- [[Godot Screenshots]]: pictures from a hidden window; headless can't draw
- [[Screenshot Reviewer]]: takes the pictures and has an [[Independent Screenshot Review|independent AI review]] them
- **Community MCP servers**: no official one yet (compare [[Unity MCP]])

## Docs
- [[Godot Docs]]
