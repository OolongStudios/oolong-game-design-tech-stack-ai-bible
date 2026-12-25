# AI Game Design Tech Stack Bible

Use these terms exactly as defined here, including their Settings.
Each note says which engines it applies to and how readable it is for an AI (ai-access: text, mixed or binary).
If you use a technology or technique that isn't defined here, say so.

## Engines

### Godot 4 (aka Godot, Godot 4.7)
*Engines: godot · Layer: rendering, lighting, scripting, data, editor · AI access: text*
Free, open-source 2D and 3D engine built from a tree of nodes, scripted in GDScript; this page covers Godot 4.6 and 4.7: https://docs.godotengine.org/en/stable/
**Use:** 2D, HD-2D and stylized 3D; projects an AI builds from the files
**AI view:** the most AI-friendly: scenes, resources and scripts are all short, readable text

#### Code and project files
- GDScript: the main scripting language; C# in the .NET build
- Godot Scene Tree: everything is a tree of nodes; scenes instance other scenes
- tscn: scenes saved as short text
- tres vs res: resources as text (.tres) or binary (.res)
- Data in Resource Files: prices, speeds and settings in .tres, one file per item
- 1 unit = 1 m: ArrayMesh and glTF 2.0
- .blend import: needs Blender's path in Editor Settings

#### Renderer and performance
- **Forward+ / Mobile / Compatibility**: the three renderers; Forward+ is clustered forward for desktop, with hundreds of dynamic lights
- RenderingDevice: Vulkan, Direct3D 12 and Metal with SPIR-V shaders; OpenGL / WebGL 2 for Compatibility
- GPU vs CPU Work: which side is slow, and what to run where
- Performance Budget: a speed cap per part, checked by a benchmark
- **HDR output**: HDR display output (4.7)
- **Compositor + CompositorEffect**: custom render passes and compute
- MultiMeshInstance3D: GPU instancing
- Automatic mesh LOD + Visibility Ranges: distance fade and culling, HLOD
- OccluderInstance3D: baked CPU occlusion culling
- ResourceLoader background loading: no built-in streaming system

#### Lighting and shadows
- SDFGI: real-time signed-distance-field GI for big scenes (Forward+)
- VoxelGI: voxel GI for a set area, real-time light changes
- LightmapGI: baked lightmaps on the GPU
- **AreaLight3D**: rectangular area lights with soft shadows (4.7)
- DirectionalLight3D PSSM 4 splits: cascaded shadow maps, PCSS-style soft shadows
- **ReflectionProbe**: local box-projected reflections
- VolumetricFog + FogVolume: volumetric fog and fog boxes

#### Materials, shaders and post
- .gdshader / VisualShader: GLSL-like shader code or a node graph; inline previews in the text editor (4.7)
- StandardMaterial3D / ORMMaterial3D: R = AO, G = Roughness, B = Metallic
- Normal Maps: OpenGL-style (green up)
- **Clearcoat · Anisotropy · Subsurface Scattering · Backlight · Parallax**: material features
- **SSAO / SSIL / SSR**: screen-space AO, indirect light and reflections
- Decal node: projected decals
- TAA + FSR 2.2: temporal AA and upscaling
- ACES / AgX: in WorldEnvironment; glow blends before tonemapping since 4.6

#### 2D
- TileMapLayer: one node per tile layer (replaces TileMap), with TileSet + TileSetAtlasSource and Terrains for auto-tiling
- Sprite2D / AnimatedSprite2D: with SpriteFrames, AnimationPlayer and Skeleton2D
- **Polygon2D / Line2D / MultiMeshInstance2D**: vector and instanced 2D
- **canvas_item shaders**: custom 2D shaders
- _draw() with cached meshes: several times faster than draw_circle and draw_arc
- PointLight2D · DirectionalLight2D · LightOccluder2D: 2D lights and shadow casters; CanvasTexture for normal maps
- **CanvasGroup**: children blend as one when they overlap
- **CanvasModulate**: global 2D tint, for day and night
- Y Sort Enabled · z_index: top-down depth sorting
- **Parallax2D**: parallax layers (replaces ParallaxBackground)
- **NavigationRegion2D + NavigationPolygon**: 2D pathfinding
- Texture Filter: Nearest + Snap 2D Transforms to Pixel: crisp pixel art, with the viewport stretch mode

#### Physics, animation and import
- Jolt: default 3D physics for new projects since 4.6; Godot Physics in 2D
- **IKModifier3D**: built-in 3D IK with TwoBoneIK3D, FABRIK3D, CCDIK3D (4.6)
- -col / -colonly: collision from mesh name suffixes

#### Multiplayer
- Godot High-Level Multiplayer: ENetMultiplayerPeer, per-node multiplayer authority, GodotSteam for Steam
- Host or headless server: one player hosts, or run headless
- Client-Side Prediction: written by hand
- Netcode per Game: host only, predicted or rollback, chosen per game

#### AI tooling
- Godot Headless: load, test, import and export with no window
- Godot Screenshots: pictures from a hidden window; headless can't draw
- Screenshot Reviewer: takes the pictures and has an independent AI review them
- **Community MCP servers**: no official one yet (compare Unity MCP)

#### Docs
- Godot Docs

### HTML5 Web Games (aka Web Games, Browser Games, HTML Games)
*Engines: web · Layer: rendering, scripting · AI access: text*
Browser games in HTML and JavaScript: Three.js or React Three Fiber in 3D, PixiJS or Canvas 2D in 2D: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
**Use:** quick prototypes, game jams, games shared by link
**AI view:** all text: one HTML file can be the whole game

#### Code and platform
- JavaScript: all game code, TypeScript included
- React: UI and React Three Fiber scenes
- Canvas: the HTML element everything draws into
- WebGL · WebGPU: the browser's GPU APIs; WebGPU adds compute shaders
- WebAssembly: fast native code in the browser (physics, Unity and Godot web exports)
- 1 unit = 1 m: glTF and Three.js

#### 3D (Three.js and React Three Fiber)
- WebGPURenderer: WebGPU renderer that falls back to WebGL 2
- TSL · GLSL ShaderMaterial: Three Shading Language node shaders, or custom vertex and fragment shaders
- **React Three Fiber + @react-three/drei**: Three.js in React, with Instances, Merged and PerformanceMonitor
- glTF 2.0 / .glb + GLTFLoader: the standard web 3D model format
- **Draco / Meshopt**: mesh compression
- **KTX2 / Basis Universal**: GPU-compressed textures, low memory
- **MeshStandardMaterial / MeshPhysicalMaterial**: PBR, with clearcoat and transmission
- glTF ORM: occlusion R, roughness G, metallic B
- PMREMGenerator: prefiltered environment lighting; bake lightmaps for GI
- Light shadow maps: PCF soft shadows
- ACESFilmicToneMapping / AgXToneMapping: filmic tone curves
- InstancedMesh / mergeGeometries: fewer draw calls
- THREE.LOD: hand-made LOD levels
- DecalGeometry: projected decals
- Fog / FogExp2: distance fog, not volumetric
- Lazy-loaded .glb chunks: load parts of the world on demand
- **three-mesh-bvh**: fast raycasts and collision
- Rapier: WebAssembly physics, 2D and 3D, deterministic option
- frameloop="demand" + capped dpr: render only when needed, cap the pixel ratio with `dpr={[1, 2]}`

#### 2D (PixiJS v8 and Canvas 2D)
- PixiJS: WebGPU renderer that falls back to WebGL 2, with WGSL / GLSL custom shaders
- ParticleContainer: many sprites in one batch
- **Sprite / TilingSprite / NineSliceSprite**: the basic sprite types
- AnimatedSprite · Spine: frame animation and the Spine skeletal runtime
- **MeshPlane / MeshRope / PerspectiveMesh**: deformable 2D meshes
- **BitmapText**: fast atlas-based text
- **AssetPack · TexturePacker**: asset packing, compression and sprite sheet atlases
- pixi-filters: displacement, CRT, glitch, shockwave, and custom light shaders
- zIndex + sortableChildren: draw order
- scaleMode 'nearest' + roundPixels: crisp pixel art; imageSmoothingEnabled = false in Canvas 2D
- **RenderTexture**: draw offscreen and reuse
- **devicePixelRatio scaling**: sharp canvas on high-DPI screens
- Tile maps: draw tiles to the canvas or use a library

#### Docs
- MDN Canvas API

### Unity (aka Unity 6, Unity 6.7)
*Engines: unity · Layer: rendering, lighting, scripting, editor · AI access: mixed*
2D and 3D engine scripted in C#, for PC, mobile and consoles; this page covers Unity 6.7 LTS with URP: https://docs.unity3d.com/Manual/index.html
**Use:** 2D or 3D games for PC, mobile and consoles
**AI view:** mixed: C# is text; scenes and prefabs are long YAML files tied together by GUIDs in .meta files; Unity MCP lets an AI work in the editor
**Settings:** Asset Serialization: Force Text · Visible Meta Files · URP (Built-In Render Pipeline is deprecated since 6.5; HDRP gets no new features)

#### Code and project files
- C#: all gameplay code
- Prefabs: reusable object templates, with Prefab Variants
- Unity YAML Scenes: .unity scenes and .prefab files saved as text
- meta files: the GUID beside every asset that links it to everything else
- 1 unit = 1 m
- .blend import: needs Blender installed; FBX and glTF also import

#### Render pipeline and performance
- URP: Universal Render Pipeline, the one Unity is adding features to
- **Forward+ / Deferred+**: clustered forward and deferred paths, no per-object light limit
- **Render Graph**: pass-level management of render targets and resources
- DirectX 11/12, Vulkan, Metal: plus WebGL 2 and WebGPU for web builds
- SRP Batcher · GPU Resident Drawer · BatchRendererGroup: fewer, cheaper draw calls
- GPU Occlusion Culling: Hi-Z depth culling, with the GPU Resident Drawer
- LOD Group: hand-made LOD meshes per object
- Additive scenes · Addressables: load parts of a big world on demand
- **Mipmap Streaming**: texture mips within a memory budget

#### Lighting and shadows
- Surface Cache GI: real-time indirect diffuse with no baking (6.7; replaces Enlighten Realtime GI)
- Adaptive Probe Volumes (APV): probe lighting, with Sky Occlusion, Lighting Scenario Blending (time of day) and Disk Streaming
- Progressive GPU Lightmapper: baked lightmaps
- Shadow atlas · cascades · PCF: atlas up to 8192, 1 to 4 directional cascades, soft shadows
- Shadowmask / Distance Shadowmask: baked static shadows mixed with real-time ones
- **Light Cookies**: projected, colored light masks
- **Rendering Layers**: choose which lights and decals touch which objects
- **Inverse-square attenuation**: physically based light falloff
- Volumetric Fog: HDRP only; URP needs a renderer feature or an asset

#### Materials, shaders and post
- Shader Graph · HLSL: node shaders or code
- **URP Lit / Complex Lit**: the PBR shaders, Complex Lit adds Clear Coat
- Metallic/Smoothness map: R = Metallic, A = Smoothness (1 minus roughness), AO as its own map
- Normal and Detail Normal maps: OpenGL-style (green up)
- **Parallax / Height Map**: fake depth without extra geometry
- Decal Renderer Feature: DBuffer or screen-space decals
- STP: Spatial-Temporal Post-processing, upscaling and AA
- Neutral / ACES: on an HDR (RGBA16F) color buffer

#### 2D
- **2D Renderer**: URP's 2D pipeline asset, for 2D lights and sorting
- Grid + Tilemap: rectangular, isometric and hex tile layers, painted with the Tile Palette; renderer modes Chunk, Individual, SRP Batch
- **Rule Tile / Animated Tile**: auto-tiling by neighbors, animated tiles
- **SpriteRenderer + Sprite Atlas v2**: sprites batched from sheets
- Animator + 2D Animation: Sprite Skin and PSD Importer for skeletal 2D from layered Photoshop files
- **Sprite Shape**: spline-based 2D terrain
- Light 2D · Shadow Caster 2D: Freeform, Sprite, Spot and Global lights; normal maps via Secondary Textures (_NormalMap, _MaskTex)
- Sorting Layers · Order in Layer · Sorting Group: plus Transparency Sort Mode: Custom Axis for Y-sorting
- **Sprite Mask**: show sprites only inside or outside a mask
- Pixel Perfect Camera: reference resolution and pixel snapping, with Point filter mode
- TilemapCollider2D + CompositeCollider2D: merged 2D collision on Box2D

#### Physics and import
- PhysX · Box2D: 3D and 2D physics
- Generate Colliders · Mesh Collider: collision from imported meshes

#### Multiplayer
- Netcode for GameObjects: Unity's own server-authoritative netcode
- Photon: Photon Fusion, with Client-Side Prediction built in
- Host mode · server build: Unity Relay for players behind home routers

#### AI tooling
- Unity MCP: MCP server in the AI Assistant package, so an AI can work in the editor

#### Docs
- Unity Manual

### Unreal Engine 5 (aka Unreal, UE5)
*Engines: unreal · Layer: rendering, lighting, scripting, editor · AI access: binary*
Epic's 3D engine for the highest visual fidelity and big worlds; this page covers Unreal Engine 5.8 and 5.9: https://dev.epicgames.com/documentation/en-us/unreal-engine
**Use:** high-end 3D and big worlds
**AI view:** hard for AI: levels, assets and Blueprints are binary .uasset files; only C++ is text. An experimental MCP plugin (5.8) lets an AI work in the editor; Unreal Engine 6 moves gameplay to Verse

#### Code and project files
- Unreal C++: the only text-based gameplay code
- Blueprints: visual scripting, saved as binary assets
- Verse: UEFN today, Unreal Engine 6 gameplay next
- uasset: the binary file behind every level and asset
- 1 uu = 1 cm: Unreal units are centimeters
- FBX · glTF · USD import: no .blend import

#### Geometry and worlds
- Nanite: LOD-less micropolygon rendering, with Nanite Tessellation, Nanite Foliage and Nanite Skeletal Meshes
- **Mesh Terrain**: mesh-based terrain with overhangs, tunnels and floating islands (5.8, experimental)
- **Procedural Vegetation Editor**: grows Nanite-ready vegetation (5.8, experimental)
- **PCG Framework**: procedural content generation graphs
- World Partition + OFPA: streaming grid with One File Per Actor
- HLOD: distant proxies for streamed-out cells
- Instanced Static Mesh / HISM: instancing outside Nanite
- Occlusion Culling: on by default, with Nanite's own culling

#### Rendering and performance
- DirectX 12 / Vulkan / Metal: RHI backends
- **PSO Precaching**: avoids shader-compile hitches
- TSR: Temporal Super Resolution, upscaling and AA
- **Scalability settings**: one renderer, scaled per platform (no pipeline choice)

#### Lighting and shadows
- Lumen: real-time multi-bounce GI, with Lumen Lite (5.8: irradiance fields with probe occlusion), the Surface Cache, and Hit Lighting reflections
- **MegaLights**: hundreds of shadowed dynamic lights (production-ready in 5.8)
- Virtual Shadow Maps (VSM): 16K virtual page-table shadows; ray-traced shadows and RTAO on supported hardware
- Volumetric Lightmap: baked indirect light for moving objects
- Exponential Height Fog · Local Fog Volumes · Volumetric Cloud: atmosphere

#### Materials, shaders and post
- Material Editor · Substrate: node materials on the slab-based Substrate framework; HLSL in Custom nodes
- **Substrate Clear Coat / SSS / Glint**: layered coats, skin, microflakes
- **Toon Shader**: stylized shading on Substrate (5.8, experimental)
- ORM: R = AO, G = Roughness, B = Metallic
- Normal Maps: DirectX-style (green down); flip the green channel for maps from other tools
- **Runtime Virtual Texturing (RVT)**: terrain blending and large-texture streaming
- DBuffer Decals: projected detail before the base pass
- **De-lit albedo**: no baked shadows in base color
- **Accumulation Depth of Field**: film-style real-time depth of field (5.8)
- Filmic tonemapper: ACES-based, with ACEScg / AgX wide-gamut color

#### 2D (Paper2D and PaperZD)
- **Paper2D**: built-in sprite and tile map plugin, little used for big 2D games
- PaperFlipbook + PaperZD: frame animation with state machines, notifies and montages
- **PaperSpriteComponent**: a static sprite quad
- PaperTileMapComponent + PaperTileSet: 2D grid layers and tile definitions
- Nearest filtering · PPU · OrthoWidth: crisp pixel art, pixels per unit, orthographic camera size
- **Masked / Translucent Unlit Sprite Material**: flat 2D shading
- Lit Sprite Material: normal-mapped sprites lit by Lumen, for HD-2D
- Translucency Sort Policy: Sort Along Axis: depth layering
- **Sprite collision**: shrink-wrapped, polygon or box
- **Constrain to Plane**: lock movement to a 2D plane
- **Sprite Sockets**: attach points for VFX and weapons

#### Physics and import
- Chaos: physics and destruction
- UCX_ / UBX_ / USP_: convex, box and sphere collision from mesh name prefixes

#### Multiplayer
- Unreal Replication: built-in, server-authoritative replication
- Listen or dedicated server: both built in
- Client-Side Prediction: built into the Character Movement Component

#### AI tooling
- **MCP plugin**: lets an AI read and change Blueprints, assets, levels, materials and meshes (5.8, experimental)

#### Docs
- Unreal Engine Docs · The Road to UE 6

## Recipes

### Check a Godot Game Without Playing It (aka Godot Self-Check, AI Test Loop)
*Engines: godot · Layer: build, rendering, ai-tooling*
How an AI checks its own Godot work, cheapest check first, before handing it to a person.
**Use:** Godot Headless · Godot Screenshots · Independent Screenshot Review · Screenshot Reviewer · Performance Budget · GPU vs CPU Work
**Settings:** 1. headless: it loads and its test passes, with no `SCRIPT ERROR` in the output · 2. changed how it looks → pictures, which also compile the shaders · 3. an independent reviewer on those pictures · 4. draws a lot or runs many copies → benchmark on a real graphics card · 5. tell the user what was checked, what wasn't, and what to try by hand · a small code change needs only step 1

### HD-2D Game (aka HD2D)
*Engines: unreal, unity, godot · Layer: rendering, lighting*
Pixel-art sprites in a lit 3D world with strong post effects, like Octopath Traveler.
**Use:** Pixel Art Setup · 2D Lighting · Sprite Animation · 2D Draw Order · Shadow Maps · Global Illumination · Volumetric Fog · Tone Mapping · TileMapLayer
**Settings:** low-poly 3D sets with small pixel-art textures and nearest filtering · sprite characters lit by the scene's lights and casting shadows · tilt-shift depth of field, bloom and fog · Unreal: Lit Sprite Material · Unity: lit sprites in URP · Godot: Sprite3D or AnimatedSprite3D with shading on

### Online Co-op for 2 to 16 Players (aka Co-op Multiplayer)
*Engines: unreal, unity, godot · Layer: networking*
Small online co-op where friends join one host, with controls that feel instant.
**Use:** Listen Server vs Dedicated Server · Server Authority · Client-Side Prediction · Unreal Replication · Photon · Netcode for GameObjects · Godot High-Level Multiplayer · Netcode per Game
**Settings:** one player hosts · the host is the authority · predict the local player, interpolate the rest · use the engine's own system first (Unreal: Replication; Unity: Netcode for GameObjects or Photon Fusion; Godot: high-level multiplayer with ENet)

### Open World 3D (aka Open World)
*Engines: unreal, unity, godot · Layer: rendering, data*
A large 3D world that streams in around the player and keeps a steady frame rate.
**Use:** World Streaming · LOD and HLOD · Occlusion Culling · GPU Instancing and Batching · Nanite · Global Illumination · Shadow Maps · Upscaling and Anti-Aliasing · Volumetric Fog
**Settings:** Unreal: World Partition, Nanite, Lumen, Virtual Shadow Maps, TSR · Unity: additive scenes or Addressables, APV with disk streaming, GPU Resident Drawer, STP · Godot: background scene loading, Visibility Ranges, SDFGI, MultiMesh for foliage

### Pick an Engine for an AI-Built Game (aka Engine Choice)
*Engines: any · Layer: build*
Choose the engine by how much of the work an AI will do from the files.
**Use:** Godot 4 · Unity · Unreal Engine 5 · HTML5 Web Games · tscn · tres vs res · Unity MCP · Blueprints · Verse
**Settings:** prototype → one HTML file · AI does most of the work → Godot · Unity: Force Text plus Unity MCP · Unreal: C++ over Blueprints, Verse and MCP in Unreal Engine 6 · top-end visuals → Unreal

## Techniques

### 2D Draw Order (aka Y-Sort, Sorting Layers, Depth Sorting)
*Engines: unreal, unity, godot, web · Layer: rendering*
Which sprite draws in front, useful for top-down and isometric depth: https://docs.godotengine.org/en/stable/classes/class_canvasitem.html
**Use:** characters walking behind and in front of props
**In each engine:** Unreal: Translucency Sort Policy: Sort Along Axis · Unity: Sorting Layers, Order in Layer, Sorting Group, Transparency Sort Mode: Custom Axis · Godot: Y Sort Enabled, z_index · Web: PixiJS zIndex with sortableChildren

### 2D Lighting (aka 2D Lights, Normal-Mapped Sprites)
*Engines: unreal, unity, godot, web · Layer: lighting*
Real-time lights and shadows on 2D sprites, useful for mood in 2D and HD-2D: https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html
**Use:** day and night, torches, normal-mapped sprites
**In each engine:** Unreal: Lit Sprite Material (normal-mapped sprites lit by Lumen) · Unity: 2D Renderer with Light 2D, Shadow Caster 2D and secondary textures (_NormalMap) · Godot: PointLight2D, DirectionalLight2D, LightOccluder2D, CanvasTexture for normal maps, CanvasModulate · Web: PixiJS filters or custom shaders

### Canvas (aka HTML Canvas, Canvas 2D)
*Engines: web · Layer: rendering*
The HTML drawing surface every browser game draws into: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
**Use:** the game view; put menus in regular HTML on top
**In each engine:** Web: 2D API, WebGL or WebGPU · Unity and Godot web exports also draw into a canvas
**Combos:** WebGL, HTML5 Web Games

### Client-Side Prediction (aka Prediction, Reconciliation)
*Engines: any · Layer: networking*
The client moves its own player at once and corrects when the server answers, so controls feel instant: https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html
**Use:** with Server Authority for movement and shooting
**In each engine:** Unreal: built into the Character Movement Component · Unity: built into Photon Fusion, by hand in Netcode for GameObjects · Godot: by hand
**Combos:** Server Authority, Unreal Replication

### Data in Resource Files (aka Data-Driven Design, Tuning Data, Catalog Resources)
*Engines: godot · Layer: data*
Every price, speed and setting lives in a `.tres` file with a typed script behind it, so the game is tuned without touching code: https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
**Use:** shop items, enemies, stages, balance, anything you'd want to change while playtesting
**Not for:** purely technical constants such as layer bits and shader maths: keep those in code
**Settings:** one resource per item in one folder · the game lists the folder, so a new file is a new item with no list to update · **the file name is the ID** in saves and over the network, so renaming a released file loses saved copies

- Declare the fields once with `@export` in a small Resource script; extend it for items that need more.
- Point at an item's scene by its path (a String) when that scene points back at the resource. Direct references both ways make a load cycle.
- Never rename an ID that players have saved, such as an achievement's.
**Proven in:** ArcadeTogether, SidewalkSweeper, ArmyDragonCommander
**Combos:** tres vs res, Godot 4, Netcode per Game

### Decals (aka Decal)
*Engines: unreal, unity, godot, web · Layer: rendering*
Projected detail like dirt, cracks and signs on top of surfaces, useful for variety without new textures: https://docs.godotengine.org/en/stable/tutorials/3d/using_decals.html
**Use:** breaking up repeated surfaces, bullet holes, footprints
**In each engine:** Unreal: DBuffer Decals · Unity: Decal Renderer Feature · Godot: Decal node · Web: Three.js DecalGeometry

### Fast 2D Drawing (aka Custom Drawing, _draw, Cached Meshes, GPU Drawing)
*Engines: godot · Layer: rendering*
Drawing shapes in Godot's `_draw()` from meshes made once, instead of rebuilding them on the CPU on every call: https://docs.godotengine.org/en/stable/tutorials/2d/custom_drawing_in_2d.html
**Use:** games drawn in code: arcade screens, vector looks, minimaps, HUD dials
**Not for:** a handful of shapes, or a shape whose outline changes every frame (a cached mesh never gets reused)
**Settings:** `draw_circle`, `draw_arc`, `draw_colored_polygon` and an unfilled `draw_rect` build a new GPU buffer on every call: 13 to 20 microseconds each, against about 1 for a cached mesh

- **Circle:** one unit disc mesh, drawn with `draw_mesh` and moved, scaled and tinted by its transform and color.
- **Arc:** cache a mesh per radius, sweep, point count and width. Cache it the second time it is seen, so arcs that keep changing size don't fill the cache.
- **Triangle or dent-free quad:** `draw_primitive`. **Rectangle outline:** four filled rectangles that don't overlap.
- **Scenery that never changes:** bake it into one mesh once; after that it is a single draw.
- **Tile floors:** bake in chunks, such as 8×8 tiles.
- **Screens inside the world:** redraw once per game tick, not every rendered frame, and switch off the SubViewports nobody can see.

```gdscript
static var disc := make_disc(64)   # an ArrayMesh of radius 1, built once
func circle(p: Vector2, r: float, c: Color) -> void:
	draw_mesh(disc, null, Transform2D(0, Vector2(r, r), 0, p), c)
```
**Proven in:** ArcadeTogether: its slowest cabinet went from 8.9 ms a frame to 1.0 ms or less (RTX 5070, 1920×1080), looking the same
**Combos:** GPU vs CPU Work, Performance Budget, GPU Instancing and Batching

### Global Illumination (aka GI, Bounce Lighting)
*Engines: unreal, unity, godot, web · Layer: lighting*
Bounced light between surfaces, useful for 3D scenes that look grounded: https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html
**Use:** baked for static scenes, real-time for moving light
**In each engine:** Unreal: Lumen (Lumen Lite in 5.8), baked lightmaps, Volumetric Lightmap · Unity: Surface Cache GI (real-time, 6.7), Adaptive Probe Volumes, Progressive GPU Lightmapper · Godot: SDFGI, VoxelGI, LightmapGI · Web: baked lightmaps and PMREM environment lighting in Three.js
**Combos:** Lumen, URP vs HDRP

### Godot Headless (aka Headless, --headless, Headless Tests)
*Engines: godot · Layer: build, ai-tooling*
Running Godot with no window, no drawing and no sound, so an AI or a build script can check a game without disturbing anyone: https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html
**Use:** does it load, do the rules work, do two copies stay in sync, imports, bakes, exports, dedicated servers
**Not for:** anything about looks. Headless uses a dummy renderer: no pictures, **shaders are never compiled**, GPU data reads back empty, and frame times leave out drawing → Godot Screenshots

| Job | Command |
|---|---|
| Import new files and class names | `godot --headless --path . --import` |
| Does a script parse? | `godot --headless --path . --check-only --script res://x.gd` |
| Does a scene run? | `godot --headless --path . res://x.tscn --quit-after 300` |
| Run a test | `godot --headless --path . --fixed-fps 60 --script tests/x.gd -- --my-option` |
| Export | `godot --headless --path . --export-release "Windows Desktop" game.exe` |

**Settings:** use the `_console` program on Windows, or you see no output · `--fixed-fps 60` stops waiting for real time, so a minute of play takes seconds and gives the same steps each run · your own options go after `--` and are read with `OS.get_cmdline_user_args()`

- **Test script:** `extends SceneTree`, start with `run.call_deferred()` in `_initialize()`, wait with `await physics_frame`, end with `quit(1)` on failure. Don't `await` in `_init()`: it hangs.
- **Autoloads:** a `--script` file is read before they exist, so `load()` game scenes inside the deferred function; don't `preload` scripts that use them. If that still fails, run a small test scene instead.
- **Drive it like a player:** send `InputEventKey` through `Input.parse_input_event()`.
- **Read the output too.** Godot can print `SCRIPT ERROR` and still exit with code 0. Always run with a time limit.
- **Test saves apart from real ones**, or a test wipes your progress.
- **Multiplayer on one PC:** start several headless copies, one host and the rest joining.
- Report what headless couldn't check. "Loads with no errors" is not "looks right".
**Proven in:** ArcadeTogether, SidewalkSweeper, ArmyDragonCommander
**Combos:** Godot Screenshots, Performance Budget, GDScript

### Godot High-Level Multiplayer (aka Godot Multiplayer, Godot Networking)
*Engines: godot · Layer: networking*
Godot's built-in multiplayer: ENet (or WebSocket, WebRTC), @rpc functions, MultiplayerSpawner and MultiplayerSynchronizer: https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html
**Use:** most Godot multiplayer, usually with one player hosting
**In each engine:** Godot: ENetMultiplayerPeer, GodotSteam for Steam
**Combos:** Listen Server vs Dedicated Server, Server Authority

### Godot Scene Tree (aka Scene Tree, Node Tree)
*Engines: godot · Layer: data, editor*
Godot's tree of nodes, where scenes are saved branches you instance inside other scenes: https://docs.godotengine.org/en/stable/getting_started/step_by_step/nodes_and_scenes.html
**Use:** everything in Godot: players, rooms and whole levels are scenes
**In each engine:** Godot: scenes as tscn · Unity: Prefabs · Unreal: Actors with Components
**Combos:** Godot 4, tscn, Prefabs

### Godot Screenshots (aka Screenshots, Off-Screen Screenshots, Hidden Window Capture)
*Engines: godot · Layer: rendering, ai-tooling*
Saving pictures of a running game from a script, so an AI can see its own work, without a window jumping up on the user's screen: https://docs.godotengine.org/en/stable/tutorials/rendering/viewports.html
**Use:** after any visual change; before and after pictures; shader checks, since a real render is the only thing that compiles them
**Not for:** `--headless`, which draws nothing. A picture needs a real window and a graphics card, but the window can be hidden
**Settings:** the ready-made way is the Screenshot Reviewer tool's `shoot.py`

| Way | How | Good for |
|---|---|---|
| Off-screen window | the scene runs as normal in a borderless window at -9000, -9000; save `root.get_texture()` | the default: the whole game with menus and HUD |
| Hidden window | `root.visible = false`, and the scene inside a SubViewport with `UPDATE_ALWAYS` | any picture size, several cameras. Not for scenes that check `current_scene`: they may not start, and the picture is blank |
| One screen in the world | the same call on that SubViewport | an arcade cabinet's or console's picture |
| Photo stage | a small scene with fixed cameras, light and background | characters, props and poses, always from the same angles |
| Blender in the background | export the pose or level headless, render it in Blender | when no window may open at all; it isn't the game's own look |

```gdscript
await RenderingServer.frame_post_draw
await RenderingServer.frame_post_draw   # the first frame can still show the old picture
view.get_texture().get_image().save_png(path)   # view = root, or your SubViewport
```

- **Stop the fullscreen flash:** the project's fullscreen setting beats `--windowed`. Override the window settings for that run: windowed, borderless, `no_focus`, far off-screen. Use a temporary `override.cfg` or a small stand-in project that links to the real folders.
- **Same picture every time:** seed the random numbers, use `--fixed-fps 60` and count ticks, not seconds.
- **Set up the moment** instead of playing to it: put the player there, start the fight, then take the picture.
- **Pick telling moments:** title, first seconds, busiest fight, menu, game over, and the worst camera angles. A quick set is 3, 10 and 30 seconds in.
- **Look at the picture before trusting it.** A blank one saves without any error; fail the run if it is one flat color.
- Wait for things to settle: a few frames for UI, longer for temporal anti-aliasing and particles.
**Proven in:** ArcadeTogether, SidewalkSweeper, QwenForge
**Combos:** Godot Headless, Independent Screenshot Review, Screenshot Reviewer

### GPU Instancing and Batching (aka Instancing, Batching, Draw Calls)
*Engines: unreal, unity, godot, web · Layer: rendering*
Drawing many copies of a mesh or sprite in few draw calls, useful for grass, crowds, props and bullets: https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html
**Use:** anything repeated hundreds or thousands of times
**In each engine:** Unreal: Nanite, Instanced Static Mesh / HISM · Unity: SRP Batcher, GPU Resident Drawer, BatchRendererGroup · Godot: MultiMeshInstance3D / MultiMeshInstance2D · Web: Three.js InstancedMesh, mergeGeometries, drei Instances; PixiJS ParticleContainer

### GPU vs CPU Work (aka GPU vs CPU, CPU Bound, GPU Bound, Bottleneck)
*Engines: godot · Layer: rendering, scripting*
Deciding which processor does a job, and finding out which one is slowing the game down: https://docs.godotengine.org/en/stable/tutorials/performance/general_optimization.html
**Use:** before optimizing anything, and when planning something with hundreds of moving parts
**Not for:** guessing; measure first with Performance Budget
**Settings:** find the slow side: compare the same scene in a window and with `--headless` (no drawing). Much faster headless = drawing is the problem, about the same = scripts or physics are · drawing has two costs: CPU time spent preparing it (many draw calls, new buffers) and GPU time spent on pixels (big screens, heavy shaders). Read them apart with `viewport_get_measured_render_time_cpu` and `_gpu`

| Give it to | Work like |
|---|---|
| CPU, main thread | rules, input, scores, anything a save or the network needs |
| CPU, worker thread | big simulations as flat packed arrays, stepped at a fixed rate; read the results only after the join |
| GPU, shaders | looks only: movement between ticks, animation, flashes, health bars, particles |
| GPU, MultiMesh | many copies of one model |
| GPU, compute shader | big grids where every cell follows the same rule, such as snow, dirt or fluid |

- Don't read GPU results back every frame: the CPU has to wait for them. Keep the version the rules need on the CPU.
- A crowd needs no node or physics body per unit: simulate arrays at 30 ticks a second and let the shader blend between ticks.
**Proven in:** ArmyDragonCommander (hundreds of soldiers: a worker-thread simulation, one MultiMesh per class, animation in the shader), SidewalkSweeper (ground cover as a compute shader)
**Combos:** Fast 2D Drawing, GPU Instancing and Batching, Performance Budget

### Graphics APIs (aka RHI, Rendering Backend)
*Engines: unreal, unity, godot, web · Layer: rendering, build*
The GPU API underneath each engine, useful for knowing what runs where: https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html
**Use:** choosing platforms and renderers
**In each engine:** Unreal: RHI over DirectX 12, Vulkan, Metal · Unity: DirectX 11/12, Vulkan, Metal, WebGL 2 and WebGPU for web · Godot: RenderingDevice (Vulkan, Direct3D 12, Metal) for Forward+ and Mobile, OpenGL / WebGL 2 for Compatibility · Web: WebGL, WebGPU

### Import Collision Shapes (aka Collision Prefixes, UCX)
*Engines: unreal, unity, godot, web · Layer: physics, build*
Marking collision meshes in the model file so the engine builds collision on import: https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html
**Use:** levels and props modelled in Blender
**In each engine:** Unreal: name prefixes UCX_ (convex), UBX_ (box), USP_ (sphere) · Godot: name suffixes like -col and -colonly · Unity: Generate Colliders on import or a Mesh Collider · Web: build colliders in Rapier or use three-mesh-bvh
**Combos:** Blender in Game Engines

### Independent Screenshot Review (aka Screenshot Review, Independent Reviewer, Fresh Eyes Review)
*Engines: any · Layer: ai-tooling, art*
A second AI that never saw the code judges the pictures, because the one that made a change sees what it meant to make: https://code.claude.com/docs/en/sub-agents
**Use:** before calling a visual change done; choosing between two versions; reviewing a whole set of art
**Not for:** motion, timing, sound or fun: a still can't show them, so a person has to play it
**Settings:** a fresh agent with no memory of the work · it gets only the pictures, one line on the genre and what the player should be doing, and a style reference if there is one · it doesn't get the code, what changed, or your opinion · it can read pictures but can't edit anything

1. Take the pictures with Godot Screenshots at the size a player sees.
2. The reviewer says what it sees first, and only then scores Read, Fit and Quality from 0 to 10.
3. Fix its top problem, take the same pictures again and use a **new** reviewer. The old one remembers.
4. Stop at SHIP, or after 3 rounds: then show the user the pictures and what is left.

- For before and after, name the files A and B, not old and new.
- The user's own taste and art direction beat the reviewer's.
- Check its claims against the picture. It can be wrong too.
**Combos:** Screenshot Reviewer, Godot Screenshots

### Listen Server vs Dedicated Server (aka Listen Server, Dedicated Server, Player-Hosted Server, Host Mode)
*Engines: any · Layer: networking*
Listen server: one player's game hosts. Dedicated server: a separate headless program hosts: https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine
**Use:** listen for co-op and small groups; dedicated for competitive games and big player counts
**In each engine:** Unreal: both built in · Unity: host mode or a server build, Unity Relay for home routers · Godot: one player hosts with ENet, or run headless as a server
**Combos:** Server Authority

### LOD and HLOD (aka LOD, HLOD, Level of Detail)
*Engines: unreal, unity, godot, web · Layer: rendering*
Simpler meshes at distance (LOD) and merged proxies for far groups (HLOD), useful for big views: https://docs.godotengine.org/en/stable/tutorials/3d/visibility_ranges.html
**Use:** open areas and long sight lines
**In each engine:** Unreal: Nanite (no LODs needed) and HLOD · Unity: LOD Group · Godot: automatic mesh LOD + Visibility Ranges (HLOD) · Web: THREE.LOD

### Lumen (aka Lumen GI)
*Engines: unreal · Layer: lighting*
Unreal's real-time Global Illumination and reflections, no baking: https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine
**Use:** moving lights, time of day, changing levels
**In each engine:** Unreal: Lumen · others: see Global Illumination
**Combos:** Nanite, Global Illumination, Unreal Engine 5

### Nanite (aka Virtualized Geometry)
*Engines: unreal · Layer: rendering*
Unreal's virtualized geometry, useful for film-quality meshes without hand-made LODs: https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine
**Use:** dense static meshes like rocks, buildings and scans
**In each engine:** Unreal: Nanite · Unity, Godot, Web: hand-made LODs
**Combos:** Lumen, Unreal Engine 5

### Netcode for GameObjects (aka NGO, Unity Netcode)
*Engines: unity · Layer: networking*
Unity's own multiplayer package, server-authoritative by default: https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@latest/
**Use:** Unity co-op and multiplayer without a third-party service
**In each engine:** Unity only · see Server Authority for the others
**Combos:** Photon, Server Authority

### Netcode per Game (aka Netcode Modes, Rollback, Rollback Netcode, Host Only)
*Engines: godot · Layer: networking*
Picking host-only, predicted or rollback netcode separately for each game or minigame, as a setting in its data file: https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html
**Use:** friend-hosted games where some parts need quicker answers than others

| Mode | How it works | Pick it for |
|---|---|---|
| Host only | the host runs it; you see your move when the host answers | turn-like games, or where only one moment matters |
| Predicted | the host runs it; your own moves show at once and get corrected | the default |
| Rollback | both PCs run it and send only inputs; a late input rewinds and replays | two-player duels: fighting games, air hockey |

**Settings:** keep everything that matters in one `state` dictionary of plain data, never Nodes · the host sends it about 30 times a second to players within 16 m and twice a second to everyone else · compress states over 256 bytes · packed arrays for long lists; remove finished objects

- **Prediction replays the game step** several times per update, so that step may change only `state`: no nodes, files or sounds. Clients set nodes from `state` afterwards.
- **Rollback needs a deterministic step:** whole numbers, a fixed tick and seeded random numbers. Godot's physics can't be rolled back, so those games need their own small physics.
- **Reaction games:** each PC times its own player from the frame it showed the signal, so lag adds to nobody's time.
- Test with fake lag, loss and jitter (80 ms, 5%), and fail on any difference between the two copies.
**Proven in:** ArcadeTogether
**Combos:** Client-Side Prediction, Server Authority, Godot High-Level Multiplayer, Data in Resource Files

### Normal Maps (aka MikkTSpace, Normal Map)
*Engines: unreal, unity, godot, web, any · Layer: art, rendering*
Surface detail baked into a texture, useful for high-poly look on low-poly meshes: https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html
**Use:** bake from high to low poly in Blender with MikkTSpace tangents so all engines shade it the same
**In each engine:** Unreal: DirectX-style (green channel down) · Unity, Godot, Blender, glTF and Three.js: OpenGL-style (green up); flip the green channel when moving maps to or from Unreal

### Occlusion Culling (aka Culling)
*Engines: unreal, unity, godot, web · Layer: rendering*
Skipping objects hidden behind others, useful for dense levels and cities: https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html
**Use:** indoor levels and towns with lots of blocking walls
**In each engine:** Unreal: on by default, with Nanite's own culling · Unity: GPU Occlusion Culling (with GPU Resident Drawer) · Godot: OccluderInstance3D (baked occluders) · Web: frustum culling only, unless you add your own

### ORM Channel Packing (aka ORM, Channel Packing)
*Engines: unreal, unity, godot, web, any · Layer: art, rendering*
Packing AO, roughness and metallic into one texture's channels, useful for fewer texture reads and cross-engine assets: https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html
**Use:** PBR materials exported from Blender or a texturing app
**In each engine:** Unreal: ORM (R = AO, G = Roughness, B = Metallic) · Godot: ORMMaterial3D, same layout · Web/glTF: occlusion R, roughness G, metallic B · Unity URP: different, Metallic map with R = Metallic and A = Smoothness (1 minus roughness), AO as its own map · Blender: save packed maps as linear, albedo as sRGB

### Performance Budget (aka Speed Cap, Benchmark, Frame Budget)
*Engines: godot · Layer: rendering, build*
A fixed limit on what one piece of the game may cost, checked by a benchmark that fails when it is passed: https://docs.godotengine.org/en/stable/classes/class_performance.html
**Use:** games made of many similar parts (cabinets, enemies, levels), so one bad part can't hide in the average
**Not for:** running with `--headless` or a software renderer: the numbers wouldn't be real, so the benchmark should refuse
**Settings:** caps for one machine on an RTX 5070-class card at 1920×1080: 3 ms frame time · 2 ms GPU time · 400 draw calls · 10 ms slowest game tick · 100 KB/s network for the whole session. Set your own for your target PC

- Measure an empty room first and take it off, so only the thing itself counts.
- Vsync off, no frame cap, fixed window size, bots playing, 2 s warm-up (shaders compile on first sight), then 5 s of samples.
- Time by the wall clock; a game timer runs slow when frames do.
- Record the average, the 99th percentile and the worst frame. An average hides hitches.
- Add one row per run to a CSV with the commit and the graphics card, and compare only rows from the same card.
- Exit code 1 when anything is over its cap.
**Proven in:** ArcadeTogether
**Combos:** GPU vs CPU Work, Fast 2D Drawing, Godot Headless

### Photon (aka Photon Fusion, PUN, Photon Quantum)
*Engines: unity · Layer: networking*
Hosted multiplayer for Unity: Fusion (with prediction), PUN 2 and Quantum: https://doc.photonengine.com/fusion/current/getting-started/fusion-intro
**Use:** Unity multiplayer without running your own servers
**In each engine:** Unity mainly · Unreal: Unreal Replication · Godot: Godot High-Level Multiplayer
**Combos:** Netcode for GameObjects, Client-Side Prediction

### Physics Engines (aka Physics, Jolt, Chaos, Rapier)
*Engines: unreal, unity, godot, web · Layer: physics*
Which physics engine each stack uses, useful for knowing what behaves the same where: https://docs.godotengine.org/en/stable/tutorials/physics/using_jolt_physics.html
**Use:** picking settings and knowing what's deterministic
**In each engine:** Unreal: Chaos · Unity: PhysX (3D), Box2D (2D) · Godot: Jolt (default 3D since 4.6), Godot Physics 2D · Web: Rapier (WebAssembly, deterministic option)

### Pixel Art Setup (aka Pixel Perfect, Nearest Filtering)
*Engines: unreal, unity, godot, web · Layer: rendering, art*
The settings that keep pixel art crisp and steady, useful for 2D and HD-2D games: https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html
**Use:** any game with pixel-art sprites or textures
**In each engine:** Unreal: nearest texture filtering, PPU (pixels per unit), OrthoWidth · Unity: Pixel Perfect Camera, Point filter mode · Godot: Texture Filter Nearest, Snap 2D Transforms to Pixel, viewport stretch mode · Web: PixiJS scaleMode 'nearest' + roundPixels; Canvas imageSmoothingEnabled = false

### PixiJS (aka Pixi, Pixi.js)
*Engines: web · Layer: rendering*
A fast 2D rendering library for the browser: https://pixijs.com/
**Use:** 2D browser games that outgrow the plain Canvas API
**In each engine:** Web only
**Combos:** WebGL, Canvas

### Prefabs (aka Prefab, Prefab Variant)
*Engines: unity · Layer: data, editor*
Unity's reusable object templates, useful for anything placed more than once: https://docs.unity3d.com/Manual/Prefabs.html
**Use:** enemies, pickups, props, UI pieces
**In each engine:** Unity: prefabs · Godot: a saved scene instanced in another (Godot Scene Tree) · Unreal: Blueprint classes and Level Instances
**Combos:** Unity, Unity YAML Scenes, Godot Scene Tree

### React (aka ReactJS, react-three-fiber, R3F)
*Engines: web · Layer: ui*
A JavaScript library that updates only the changed parts of a page, useful for fast menus and UI: https://react.dev/
**Use:** menus, HUDs and tools around a web game; react-three-fiber puts Three.js in React
**In each engine:** Web only
**Combos:** Three.js, Canvas

### Server Authority (aka Server-Authoritative, Authoritative Server)
*Engines: any · Layer: networking*
The server decides what really happens; clients send inputs and show the result: https://www.gabrielgambetta.com/client-server-game-architecture.html
**Use:** online games where cheating or disagreement matters
**In each engine:** Unreal: built in (Unreal Replication) · Unity: Netcode for GameObjects, Photon Fusion · Godot: multiplayer authority per node (Godot High-Level Multiplayer)
**Combos:** Client-Side Prediction, Listen Server vs Dedicated Server

### Shader Languages (aka Shaders, Shader Graph, HLSL, GLSL, WGSL)
*Engines: unreal, unity, godot, web, any · Layer: rendering, scripting*
How each engine writes custom shaders, in nodes or code: https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/shading_language.html
**Use:** custom looks, effects and post-processing
**In each engine:** Unreal: Material Editor nodes, Substrate, HLSL in Custom nodes · Unity: Shader Graph, HLSL · Godot: .gdshader (GLSL-like text) or VisualShader · Web: GLSL, WGSL, TSL (Three.js) · Blender: shader nodes, MaterialX for interchange
**AI view:** text shaders (Godot .gdshader, HLSL, GLSL, WGSL, TSL) are easy for an AI; node graphs in Unreal's Material Editor are not

### Shadow Maps (aka Shadows, VSM, Cascaded Shadow Maps)
*Engines: unreal, unity, godot, web · Layer: lighting*
How each engine draws real-time shadows, useful for picking shadow settings per platform: https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html
**Use:** any lit 3D scene; tune resolution and cascades for the camera distance
**In each engine:** Unreal: Virtual Shadow Maps (VSM), ray-traced shadows · Unity: shadow atlas up to 8192, directional cascades 1 to 4, soft shadows (PCF), Shadowmask for mixed lighting · Godot: DirectionalLight3D PSSM 4 splits, soft shadows (PCSS-style), AreaLight3D soft shadows (4.7) · Web: Three.js shadow maps on lights (PCF soft)

### Sprite Animation (aka Flipbook, 2D Animation)
*Engines: unreal, unity, godot, web · Layer: animation*
Frame-by-frame and skeletal 2D animation, useful for characters and effects: https://docs.godotengine.org/en/stable/tutorials/2d/2d_sprite_animation.html
**Use:** 2D characters, NPCs, VFX
**In each engine:** Unreal: PaperFlipbook, PaperZD state machines · Unity: Animator + 2D Animation (Sprite Skin, PSD Importer) · Godot: AnimatedSprite2D + SpriteFrames, AnimationPlayer, Skeleton2D · Web: PixiJS AnimatedSprite, Spine · drawing: Blender Grease Pencil

### Three.js (aka ThreeJS, three)
*Engines: web · Layer: rendering*
The most-used JavaScript 3D library, on WebGL or WebGPU: https://threejs.org/docs/
**Use:** 3D browser games; load .glb models from Blender
**In each engine:** Web only
**Combos:** WebGL, React, Blender in Game Engines

### TileMapLayer (aka Godot TileMap, Tile Map Layer)
*Engines: godot · Layer: data, editor*
Godot's 2D tile grid node, useful for tilemaps and 2D or HD-2D games: https://docs.godotengine.org/en/stable/classes/class_tilemaplayer.html
**Use:** 2D levels on a grid: platformers, top-down maps, terrain with auto-tiling
**In each engine:** Godot: TileMapLayer · Unity: Tilemap with Tile Palette (https://docs.unity3d.com/Manual/Tilemap.html) · Unreal: Paper2D tile maps (little used) · Web: draw tiles to a Canvas or use a library
**Combos:** Godot 4, tres vs res

### Tone Mapping (aka Tonemapping, ACES, AgX)
*Engines: unreal, unity, godot, web, any · Layer: rendering*
Turning HDR scene light into screen colors, useful for keeping the look the same across engines: https://docs.godotengine.org/en/stable/tutorials/3d/environment_and_post_processing.html
**Use:** pick one curve early and use it in look-dev and in the engine
**In each engine:** Unreal: filmic tonemapper (ACES-based) · Unity URP: Neutral or ACES · Godot: ACES or AgX in WorldEnvironment (glow blends before tonemapping since 4.6) · Web: Three.js ACESFilmicToneMapping, AgXToneMapping · Blender: AgX view transform

### Unit Scale (aka Scale, Units)
*Engines: unreal, unity, godot, web, any · Layer: build, art*
How big one unit is in each engine, useful for models that import at the right size: https://docs.godotengine.org/en/stable/tutorials/3d/introduction_to_3d.html
**Use:** set it once in Blender and every export lands at the right size
**In each engine:** Unreal: 1 unit = 1 cm · Unity: 1 unit = 1 m · Godot: 1 unit = 1 m · glTF and Three.js: 1 m · Blender: work in meters and apply transforms (scale 1, rotation 0) before export
**Combos:** Blender in Game Engines

### Unity MCP (aka Unity AI MCP)
*Engines: unity · Layer: ai-tooling, editor*
Unity's MCP server, useful for letting an AI agent work inside the Unity Editor: https://docs.unity3d.com/Packages/com.unity.ai.assistant@2.0/manual/unity-mcp-overview.html
**Use:** scenes, assets, scripts and the console through tool calls instead of editing YAML
**In each engine:** Unity: AI Assistant package · Unreal: experimental MCP plugin since UE 5.8 · Godot: community MCP servers
**Combos:** Unity, Unity YAML Scenes

### Unreal Replication (aka Replication, UE Replication)
*Engines: unreal · Layer: networking*
Unreal's built-in server-authoritative networking: replicated actors, properties and RPCs: https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine
**Use:** any multiplayer Unreal game
**In each engine:** Unreal: UPROPERTY(Replicated), UFUNCTION(Server), (Client), (NetMulticast)
**Combos:** Server Authority, Client-Side Prediction, Unreal Engine 5

### Upscaling and Anti-Aliasing (aka TSR, STP, FSR, TAA, Upscaling)
*Engines: unreal, unity, godot, web · Layer: rendering*
Temporal upscalers and AA, useful for rendering at lower resolution and keeping edges smooth: https://docs.godotengine.org/en/stable/tutorials/3d/3d_antialiasing.html
**Use:** every 3D game that needs speed on mid-range GPUs
**In each engine:** Unreal: TSR (Temporal Super Resolution) · Unity: STP (Spatial-Temporal Post-processing) · Godot: TAA + FSR 2.2 · Web: browser MSAA, cap the pixel ratio (dpr 1 to 2)

### URP vs HDRP (aka URP, HDRP, Render Pipeline)
*Engines: unity · Layer: rendering*
Unity's two render pipelines: URP for every platform, HDRP for high-end visuals: https://docs.unity3d.com/Manual/render-pipelines.html
**Use:** URP by default; HDRP for high-fidelity PC and console
**In each engine:** Unity only · Godot picks a renderer (Forward+, Mobile, Compatibility) · Unreal has one renderer with scalability settings
**Combos:** Unity, Global Illumination

### Volumetric Fog (aka Fog, God Rays)
*Engines: unreal, unity, godot, web · Layer: lighting*
Fog that light scatters through, useful for mood, light shafts and depth: https://docs.godotengine.org/en/stable/tutorials/3d/volumetric_fog.html
**Use:** atmosphere, god rays, hiding distance
**In each engine:** Unreal: Exponential Height Fog with volumetric fog, Local Fog Volumes, Volumetric Cloud · Unity: HDRP volumetric fog; URP needs a renderer feature or asset · Godot: VolumetricFog + FogVolume · Web: Three.js Fog / FogExp2 (not volumetric)

### WebAssembly (aka WASM)
*Engines: web · Layer: build*
Compiled code that runs in the browser at near-native speed; how engines run on the web: https://developer.mozilla.org/en-US/docs/WebAssembly
**Use:** Unity and Godot web exports; native code in the browser
**In each engine:** Unity and Godot: web export · Unreal: no official web export
**Combos:** HTML5 Web Games, WebGL

### WebGL (aka WebGL 2)
*Engines: web · Layer: rendering*
The browser's GPU drawing API, supported everywhere: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API
**Use:** 3D or fast 2D in the browser
**In each engine:** Web: directly or through Three.js or PixiJS · Unity and Godot web exports use WebGL 2
**Combos:** WebGPU, Canvas, Three.js

### WebGPU (aka Web GPU)
*Engines: web · Layer: rendering*
The newer browser GPU API with compute shaders: https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API
**Use:** heavy rendering or GPU compute in the browser
**In each engine:** Web: Three.js has a WebGPU renderer
**Combos:** WebGL, Three.js

### World Streaming (aka Level Streaming, World Partition, Open World Streaming)
*Engines: unreal, unity, godot, web · Layer: data, build*
Loading and unloading parts of a big world as the player moves, useful for open worlds: https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine
**Use:** worlds too big to keep in memory at once
**In each engine:** Unreal: World Partition + One File Per Actor, HLOD · Unity: additive scenes, Addressables, APV Disk Streaming for lighting · Godot: no built-in system; load scenes in the background with ResourceLoader · Web: lazy-load .glb chunks

## Languages

### Blueprints (aka Blueprint, BP, Visual Scripting)
*Engines: unreal · Layer: scripting · AI access: binary*
Unreal's node-based visual scripting: https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprints-visual-scripting-in-unreal-engine
**Use:** designers wiring gameplay in the editor
**AI view:** the worst format for AI: stored inside binary uasset files, so it can't be read or edited from the files. Being replaced by Verse in Unreal Engine 6
**Combos:** Unreal Engine 5, uasset, Verse

### C# (aka C Sharp)
*Engines: unity, godot · Layer: scripting · AI access: text*
Unity's scripting language, also in Godot's .NET build: https://docs.unity3d.com/Manual/ScriptingSection.html · Godot: https://docs.godotengine.org/en/stable/tutorials/scripting/c_sharp/index.html
**Use:** Unity gameplay code; Godot projects that want C#
**AI view:** plain-text .cs files AIs know well
**Combos:** Unity, Prefabs

### GDScript (aka GD Script)
*Engines: godot · Layer: scripting · AI access: text*
Godot's Python-like scripting language with optional types: https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_basics.html
**Use:** almost all Godot gameplay code
**AI view:** short plain-text .gd files; type hints help an AI catch mistakes
**Combos:** Godot 4, Godot Scene Tree

### JavaScript (aka JS, TypeScript, TS)
*Engines: web · Layer: scripting · AI access: text*
The browser's programming language (TypeScript adds types): https://developer.mozilla.org/en-US/docs/Web/JavaScript
**Use:** every web game
**AI view:** plain text that runs straight in the browser
**Combos:** HTML5 Web Games, Canvas

### Unreal C++ (aka UE C++)
*Engines: unreal · Layer: scripting · AI access: mixed*
C++ with Unreal's macros (UCLASS, UPROPERTY, UFUNCTION) for core gameplay: https://dev.epicgames.com/documentation/en-us/unreal-engine/programming-with-cplusplus-in-unreal-engine
**Use:** core systems and fast gameplay code in Unreal
**AI view:** text, but slow to build and tangled with Blueprint-only settings stored in binary uasset files
**Combos:** Unreal Engine 5, Blueprints

### Verse (aka Verse Lang)
*Engines: unreal · Layer: scripting · AI access: text*
Epic's programming language for UEFN today and Unreal Engine 6 gameplay next: https://dev.epicgames.com/documentation/en-us/fortnite/verse-language-get-started-in-unreal-editor-for-fortnite
**Use:** UEFN islands now; Unreal Engine 6 gameplay
**AI view:** plain text, far friendlier to AI than Blueprints
**Combos:** Unreal Engine 5, Blueprints

## File Formats

### meta files (aka .meta)
*Engines: unity · Layer: data · AI access: text*
The .meta file next to every Unity asset, holding its GUID and import settings: https://docs.unity3d.com/Manual/AssetMetadata.html
**Use:** always commit and move them with their asset
**AI view:** text; a lost or mismatched .meta breaks every reference to the asset
**Combos:** Unity, Unity YAML Scenes

### tres vs res (aka .tres, .res, Godot Resource)
*Engines: godot · Layer: data · AI access: text*
Godot resources as text (.tres) or binary (.res), useful for keeping game data and settings out of code: https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
**Use:** .tres for data and tuning an AI or person edits; .res for big generated data
**AI view:** .tres is short text an AI can read and change
**Combos:** Godot 4, tscn

### tscn (aka .tscn, Godot Scene File)
*Engines: godot · Layer: data · AI access: text*
Godot's text scene file: https://docs.godotengine.org/en/stable/contributing/development/file_formats/tscn.html
**Use:** every Godot scene
**AI view:** readable text; an AI can add nodes and change properties directly
**Combos:** Godot Scene Tree, tres vs res

### uasset (aka .uasset, .umap)
*Engines: unreal · Layer: data · AI access: binary*
Unreal's binary file for every asset (levels are .umap): https://dev.epicgames.com/documentation/en-us/unreal-engine/
**Use:** everything in an Unreal project's Content folder
**AI view:** binary: an AI has to go through the editor or C++, not the files
**Combos:** Unreal Engine 5, Blueprints

### Unity YAML Scenes (aka .unity, .prefab, Unity YAML)
*Engines: unity · Layer: data · AI access: mixed*
Unity scenes, prefabs and assets saved as YAML text (Force Text): https://docs.unity3d.com/Manual/TextSceneFormat.html
**Use:** every Unity project with version control or AI help
**AI view:** text, but objects point to each other by IDs and GUIDs; an AI can change values but shouldn't invent references
**Combos:** Unity, Prefabs, meta files

## Pipelines

### Blender in Game Engines (aka .blend Import)
*Engines: unreal, unity, godot · Layer: art, build*
How each engine takes models from Blender: Godot https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html · Unity https://docs.unity3d.com/Manual/HOWTO-ImportObjectBlender.html
**Use:** keep the .blend as the source and let the engine import it
**In each engine:** Godot: imports .blend directly (needs Blender's path in Editor Settings) · Unity: imports .blend directly (needs Blender installed) · Unreal: no .blend import, export FBX, glTF or USD · Web: export .glb for Three.js
**Combos:** Blender, Godot 4, Unity, Unreal Engine 5

## Tools

### Blender (aka bpy, Blender 5.2)
*Engines: any · Layer: art, animation · AI access: mixed*
Free 3D app for modelling, rigging and animation, scriptable with Python (bpy); this page covers Blender 5.2 LTS: https://docs.blender.org/api/current/index.html
**Use:** 3D models, animation and 2D Grease Pencil art for any engine
**AI view:** .blend is binary, but an AI can build and change models with bpy scripts, also headless (`blender --background --python script.py`)

#### Into a game engine
- Blender in Game Engines: Godot and Unity import .blend; Unreal needs FBX, glTF or USD
- **glTF 2.0 / FBX / OpenUSD**: export formats
- Applied transforms: work in meters, scale 1, rotation 0 before export
- Collision meshes: named by each engine's prefix or suffix rules
- **Max 4 bone influences per vertex**: the GPU skinning limit in many engines

#### Modelling
- **Quad topology**: subdivision-ready, no n-gons, clean edge loops
- **Watertight manifold mesh**: no holes or flipped normals
- **Weighted Normals / Bevel Weights**: hard-surface shading without a high-poly model
- **Geometry Nodes**: procedural scatter, cables, modular assembly
- **UDIM tiles**: multi-tile UVs for hero assets

#### Textures and baking
- MikkTSpace tangent space: normal maps that match across engines
- **High-to-low poly cage bake**: clean normal and AO bakes
- ORM packing: albedo and emissive as sRGB; roughness, metal, AO and normal as linear
- **16-bit PNG / OpenEXR**: banding-free height, displacement and normals
- Shader nodes · MaterialX: materials, with MaterialX for engine-agnostic graphs
- **Cycles / EEVEE**: path-traced and real-time renderers
- AgX view transform: Blender's default tone mapping

#### Rigging and animation
- **T-pose / A-pose bind pose**: rest pose for rigs
- **ARKit 52 shape keys**: face blendshapes
- **VAT (Vertex Animation Textures)**: baked cloth, fluid and destruction
- Cascadeur: physics-aware character animation, alongside Blender

#### 2D (Grease Pencil 3)
- Grease Pencil 3: stroke and fill drawing in 3D space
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

### Cascadeur (aka Cascadeur Animation)
*Engines: any · Layer: animation*
Character animation app with physics tools and AI-assisted posing for natural motion: https://cascadeur.com/help
**Use:** hand-keyed character animation that looks physically right
**AI view:** worked by hand in the app; it has a Python scripting API
**Combos:** Blender

## References

### Godot Docs
*Engines: godot · Layer: editor*
Godot's official manual and class reference.
**Use:** exact node, property and file format details
**Link:** https://docs.godotengine.org/en/stable/
**Combos:** Godot 4

### MDN Canvas API
*Engines: web · Layer: rendering*
Mozilla's reference for the Canvas, WebGL and WebGPU browser APIs.
**Use:** exact browser API details for web games
**Link:** https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
**Combos:** Canvas, WebGL

### The Road to UE 6
*Engines: unreal · Layer: scripting, ai-tooling*
Epic's June 2026 roadmap for Unreal Engine 6: one engine for UE5 and UEFN, Verse and Scene Graph for gameplay, MCP access, early access targeted for the end of 2027.
**Use:** checking what changes for Blueprints, C++ and Verse
**Link:** https://www.unrealengine.com/en-US/news/the-road-to-ue-6
**Combos:** Verse, Unreal Engine 5

### Unity Manual
*Engines: unity · Layer: editor*
Unity's official manual and scripting reference.
**Use:** exact component, setting and package details
**Link:** https://docs.unity3d.com/Manual/index.html
**Combos:** Unity

### Unreal Engine Docs
*Engines: unreal · Layer: editor*
Epic's official Unreal Engine documentation.
**Use:** exact feature, class and setting details
**Link:** https://dev.epicgames.com/documentation/en-us/unreal-engine
**Combos:** Unreal Engine 5

## Utilities

### Screenshot Reviewer (aka shoot.py, godot-screenshot-reviewer)
*Engines: godot · Layer: ai-tooling, rendering*
Two parts: `shoot.py` takes pictures of any Godot 4 scene without a window popping up, and `godot-screenshot-reviewer.md` is an independent AI reviewer that judges them. Viewports: https://docs.godotengine.org/en/stable/tutorials/rendering/viewports.html
**Use:** after a visual change in a Godot project: take pictures, have them reviewed, fix, repeat
**Not for:** Unity, Unreal or web games (the reviewer works on any picture, `shoot.py` doesn't); mouse-driven moments: it can only press input actions
**Settings:** `python shoot.py <project> res://scene.tscn <output folder> --at 1,3,10 --size 1280x720 --do jump@1.5,move_right@2:0.8` · Godot's console program in `--godot` or the `GODOT` variable · keep `shoot.gd` next to `shoot.py` · it runs the scene as the real main scene · exit code 0 only if every picture was saved, isn't one flat color, and Godot printed no script or shader error · it adds an `override.cfg` to the project while it runs, removes it after, and refuses to start if there already is one · it plays with the project's normal save files

**Reviewer in Claude Code:** copy `godot-screenshot-reviewer.md` into the project's `.claude/agents/` (or `~/.claude/agents/` for every project) and ask:

```text
Use the godot-screenshot-reviewer agent on <picture paths>.
Genre: <genre>. The player should be <doing what>.
```

**In another AI:** start a new chat, paste the file's text below its `---` block, and attach the pictures.
**Get it:** https://raw.githubusercontent.com/OolongStudios/oolong-ai-game-design-tech-stack-bible/main/Utilities/Screenshot%20Reviewer/shoot.py · `shoot.gd` and `godot-screenshot-reviewer.md` in the same folder
**Combos:** Godot Screenshots, Independent Screenshot Review, Godot Headless
