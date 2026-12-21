# AI Game Design Tech Stack Bible

Use these terms exactly as defined here, including their Settings.
Each note says which engines it applies to and how readable it is for an AI (ai-access: text, mixed or binary).
If you use a technology or technique that isn't defined here, say so.

## Keyword Sheets

### Blender Keywords (aka Blender 5.2 Keywords)
*Engines: any · Layer: art, animation*
Keyword sheet for Blender 5.2 LTS: 3D asset authoring and export, and Grease Pencil 2D: https://docs.blender.org/api/current/index.html

**3D · Authoring and export**
See: Blender in Game Engines · Unit Scale · Normal Maps · ORM Channel Packing · Import Collision Shapes · Shader Languages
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
- glTF 2.0 / FBX / OpenUSD (export formats; see Blender in Game Engines)
- MaterialX (engine-agnostic shader graphs)
- Max 4 bone influences per vertex (GPU skinning limit in many engines)
- T-pose / A-pose bind pose + ARKit 52 shape keys (rigs and face blendshapes)
- VAT, Vertex Animation Textures (baked cloth, fluid, destruction)

**2D · Grease Pencil 3**
See: Sprite Animation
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
**Combos:** Blender, Blender in Game Engines, Cascadeur

### Godot 4 Keywords (aka Godot Keywords, Godot 4.7 Keywords)
*Engines: godot · Layer: rendering, lighting, build*
Keyword sheet for Godot 4.6 and 4.7, 3D and 2D, for prompts and planning: https://docs.godotengine.org/en/stable/

**3D · Renderer and geometry**
See: Graphics APIs · GPU Instancing and Batching · LOD and HLOD · Occlusion Culling · Physics Engines · Unit Scale
- Forward+ renderer (clustered forward, desktop)
- RenderingDevice (Vulkan / Direct3D 12 / Metal backend, SPIR-V shaders)
- HDR output (4.7: HDR display output)
- Clustered lighting (hundreds of dynamic lights)
- Compositor + CompositorEffect (custom render passes and compute)
- MultiMeshInstance3D (GPU instancing)
- ArrayMesh / glTF 2.0 (1 unit = 1 meter)
- Visibility Ranges (distance LOD fade and culling, HLOD)
- OccluderInstance3D (CPU occlusion culling)
- Jolt Physics (default 3D physics for new projects since 4.6)
- IKModifier3D (4.6: built-in 3D IK, with TwoBoneIK3D, FABRIK3D, CCDIK3D and more)

**3D · Lighting, GI and shadows**
See: Global Illumination · Shadow Maps · Volumetric Fog
- SDFGI (real-time signed-distance-field GI for big scenes, Forward+)
- VoxelGI (voxel GI for a set area, real-time light changes)
- LightmapGI (baked lightmaps on the GPU)
- AreaLight3D (4.7: rectangular area lights with soft shadows)
- Soft shadows, PCSS-style (contact-hardening shadows)
- DirectionalLight3D PSSM 4 splits (cascaded shadow maps)
- ReflectionProbe (local box-projected reflections)
- VolumetricFog + FogVolume (volumetric fog boxes)

**3D · Materials, shaders and post**
See: Shader Languages · ORM Channel Packing · Normal Maps · Decals · Upscaling and Anti-Aliasing · Tone Mapping
- StandardMaterial3D / ORMMaterial3D (R = AO, G = Roughness, B = Metallic)
- .gdshader / VisualShader (shader code or node graph)
- Inline shader previews (4.7: in the text shader editor)
- Clearcoat, Anisotropy, Subsurface Scattering, Backlight, Parallax
- SSAO / SSIL / SSR (screen-space AO, indirect light and reflections)
- TAA + FSR 2.2 (temporal AA and upscaling)
- WorldEnvironment + ACES / AgX tonemapping (glow blends before tonemapping since 4.6)

**2D · TileMapLayer and CanvasItem**
See: Pixel Art Setup · Sprite Animation · 2D Lighting · 2D Draw Order
- TileMapLayer (one node per tile layer; replaces TileMap)
- TileSet + TileSetAtlasSource (tile sheet and tile data)
- Terrains (auto-tiling rules)
- Sprite2D / AnimatedSprite2D (SpriteFrames)
- Polygon2D / Line2D / MultiMeshInstance2D (vector and instanced 2D)
- canvas_item shaders (2D custom shaders)
- CanvasTexture (diffuse + normal + specular for 2D lighting)
- PointLight2D / DirectionalLight2D (2D lights)
- LightOccluder2D + OccluderPolygon2D (2D shadow casters)
- CanvasGroup (merge children so overlaps blend as one)
- CanvasModulate (global 2D tint, day and night)
- Y Sort Enabled (top-down depth sorting)
- Parallax2D (replaces ParallaxBackground)
- NavigationRegion2D + NavigationPolygon (2D pathfinding)
- Texture Filter: Nearest + Snap 2D Transforms to Pixel (crisp pixel art)
**Combos:** Godot 4, TileMapLayer, Godot Scene Tree, tres vs res

### Unity 6 Keywords (aka Unity Keywords, Unity 6.7 Keywords)
*Engines: unity · Layer: rendering, lighting, build*
Keyword sheet for Unity 6.7 LTS with URP, 3D and 2D, for prompts and planning: https://docs.unity3d.com/Manual/index.html
Built-In Render Pipeline is deprecated (since 6.5) and HDRP gets no new features; URP is where Unity is adding features.

**3D · Pipeline, batching and culling**
See: GPU Instancing and Batching · Occlusion Culling · Graphics APIs
- URP, Universal Render Pipeline (the main render pipeline; see URP vs HDRP)
- Forward+ (clustered forward; no per-object light limit)
- Deferred+ (clustered deferred path)
- Render Graph (pass-level resource and render target management)
- SRP Batcher (fast batching of shader constant buffers)
- GPU Resident Drawer (automatic GPU instanced drawing)
- BatchRendererGroup, BRG (low-level instanced batch API)
- GPU Occlusion Culling (Hi-Z depth buffer culling)

**3D · Lighting, GI and shadows**
See: Global Illumination · Shadow Maps · Volumetric Fog
- Surface Cache GI (6.7: real-time indirect diffuse, no baking; replaces Enlighten Realtime GI, now deprecated)
- Adaptive Probe Volumes, APV (probe-based indirect lighting)
- APV Sky Occlusion (outdoor bounce dimming)
- APV Lighting Scenario Blending (time-of-day crossfade)
- APV Disk Streaming (probe streaming for big worlds)
- Progressive GPU Lightmapper (baked lightmaps)
- Shadowmask / Distance Shadowmask (mixed static and dynamic shadows)
- Shadow atlas resolution up to 8192 (main and additional lights)
- Directional light cascades (1 to 4 cascades)
- Soft shadows, PCF (percentage-closer filtering)
- Light Cookies (projected light masks, color supported)
- Inverse-square attenuation (physically based falloff)
- Rendering Layers (light and decal culling layers)

**3D · Materials, shaders and post**
See: Shader Languages · ORM Channel Packing · Normal Maps · Decals · Upscaling and Anti-Aliasing · Tone Mapping
- URP Lit / Complex Lit (PBR shaders)
- Clear Coat (second transparent layer)
- Detail Normal Map (close-up surface detail)
- Parallax / Height Map (fake depth without geometry)
- Decal Renderer Feature (DBuffer or screen-space decals)
- Metallic/Smoothness map (R = Metallic, A = Smoothness, the inverse of roughness)
- Separate occlusion map (AO texture slot)
- Mipmap Streaming (memory-budgeted texture mips)
- STP, Spatial-Temporal Post-processing (upscaling and AA)
- HDR color buffer, RGBA16F (linear floating-point color)

**2D · URP 2D and Tilemaps**
See: Pixel Art Setup · Sprite Animation · 2D Lighting · 2D Draw Order · TileMapLayer
- 2D Renderer (URP's 2D lighting and sorting pipeline asset)
- Grid + Tilemap (rectangular, isometric and hex tile layers)
- Tilemap Renderer modes: Chunk / Individual / SRP Batch
- Rule Tile / Animated Tile (auto-tiling by neighbors, animated frames)
- SpriteRenderer + Sprite Atlas v2 (batched sprite sheets)
- 2D Animation: Sprite Skin, PSD Importer (skeletal 2D from layered Photoshop files)
- Sprite Shape (spline-based 2D terrain)
- Light 2D: Freeform, Sprite, Spot, Global (2D lights)
- Shadow Caster 2D / Composite Shadow Caster 2D (2D shadows)
- Secondary Textures: _NormalMap, _MaskTex (normal and mask maps for lit sprites)
- Sprite-Lit-Default / Sprite-Unlit-Default (2D shader presets)
- Transparency Sort Mode: Custom Axis (Y-sorting for 2.5D and isometric)
- Sorting Layer / Order in Layer / Sorting Group (draw order)
- Sprite Mask (show inside or outside a mask)
- Pixel Perfect Camera (reference resolution and pixel snapping)
- TilemapCollider2D + CompositeCollider2D (merged 2D collision)

**AI tooling**
- Unity MCP (MCP server in the AI Assistant package)
**Combos:** Unity, URP vs HDRP, Prefabs, Unity MCP

### Unreal Engine 5 Keywords (aka UE5 Keywords, Unreal Keywords)
*Engines: unreal · Layer: rendering, lighting, build*
Keyword sheet for Unreal Engine 5 (5.8 and 5.9), 3D and 2D, for prompts and planning: https://dev.epicgames.com/documentation/en-us/unreal-engine

**3D · Pipeline, geometry and worlds**
See: LOD and HLOD · World Streaming · Unit Scale · Import Collision Shapes · Graphics APIs
- DirectX 12 / Vulkan / Metal (RHI backends)
- Nanite (LOD-less micropolygon cluster rendering)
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
See: Global Illumination · Shadow Maps · Volumetric Fog
- Lumen Global Illumination (real-time multi-bounce GI)
- Lumen Lite (5.8: faster Lumen mode using irradiance fields with probe occlusion)
- Lumen Surface Cache (mesh cards storing indirect diffuse)
- Lumen Reflections, Hit Lighting (ray-traced specular reflections)
- MegaLights (production-ready in 5.8: hundreds of shadowed dynamic lights)
- Virtual Shadow Maps, VSM (16K virtual page-table shadows)
- Ray-Traced Shadows / RTAO (hardware ray-traced shadows and AO)
- Volumetric Lightmap (indirect light grid for moving objects)
- Exponential Height Fog + Volumetric Cloud (atmosphere)

**3D · Materials, shaders and post**
See: Shader Languages · ORM Channel Packing · Normal Maps · Decals · Upscaling and Anti-Aliasing · Tone Mapping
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
See: Pixel Art Setup · Sprite Animation · 2D Lighting · 2D Draw Order · TileMapLayer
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
**Combos:** Unreal Engine 5, Nanite, Lumen, Blueprints

### Web Keywords (aka HTML5 Keywords, Three.js Keywords, PixiJS Keywords)
*Engines: web · Layer: rendering, build*
Keyword sheet for browser games: Three.js / React Three Fiber in 3D, PixiJS / Canvas 2D in 2D: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API

**3D · Three.js and React Three Fiber**
See: Three.js · React · WebGPU · GPU Instancing and Batching · Tone Mapping · Physics Engines
- WebGPURenderer (WebGPU, falls back to WebGL 2)
- Compute shaders (WebGPU GPU compute)
- TSL, Three Shading Language (node-based shaders for WebGPU and WebGL)
- GLSL ShaderMaterial (custom vertex and fragment shaders)
- React Three Fiber + @react-three/drei (Instances, Merged, PerformanceMonitor)
- glTF 2.0 / .glb + GLTFLoader (standard web 3D models)
- Draco / Meshopt (mesh compression)
- KTX2 / Basis Universal (GPU-compressed textures, low memory)
- MeshStandardMaterial / MeshPhysicalMaterial (PBR, clearcoat, transmission)
- PMREMGenerator (prefiltered environment lighting)
- ACESFilmicToneMapping (filmic tone curve)
- InstancedMesh / mergeGeometries (fewer draw calls)
- three-mesh-bvh (fast raycasts and collision)
- Rapier (WebAssembly physics, 2D and 3D, deterministic option)
- frameloop="demand" + dpr={[1, 2]} (R3F: render only when needed, cap pixel ratio)

**2D · PixiJS v8 and Canvas 2D**
See: PixiJS · Canvas · Pixel Art Setup · Sprite Animation
- PixiJS v8 WebGPU renderer (falls back to WebGL 2)
- WGSL / GLSL custom shaders
- ParticleContainer (many sprites in one batch)
- Sprite / AnimatedSprite / TilingSprite / NineSliceSprite
- MeshPlane / MeshRope / PerspectiveMesh (deformable 2D meshes)
- BitmapText (fast atlas-based text)
- AssetPack (asset packing, compression and manifests)
- TexturePacker (sprite sheet atlases)
- Spine (skeletal 2D animation runtime for PixiJS)
- pixi-filters (displacement, CRT, glitch, shockwave)
- scaleMode 'nearest' + roundPixels (crisp pixel art)
- RenderTexture (draw offscreen and reuse)
- devicePixelRatio scaling (sharp canvas on high-DPI screens)
- imageSmoothingEnabled = false (crisp pixels in Canvas 2D)
**Combos:** HTML5 Web Games, Three.js, PixiJS, Canvas, WebGPU, React

## Recipes

### HD-2D Game (aka HD2D)
*Engines: unreal, unity, godot · Layer: rendering, lighting*
Pixel-art sprites in a lit 3D world with strong post effects, like Octopath Traveler.
**Use:** Pixel Art Setup · 2D Lighting · Sprite Animation · 2D Draw Order · Shadow Maps · Global Illumination · Volumetric Fog · Tone Mapping · TileMapLayer
**Settings:** low-poly 3D sets with small pixel-art textures and nearest filtering · sprite characters lit by the scene's lights and casting shadows · tilt-shift depth of field, bloom and fog · Unreal: Lit Sprite Material · Unity: lit sprites in URP · Godot: Sprite3D or AnimatedSprite3D with shading on

### Online Co-op for 2 to 16 Players (aka Co-op Multiplayer)
*Engines: unreal, unity, godot · Layer: networking*
Small online co-op where friends join one host, with controls that feel instant.
**Use:** Listen Server vs Dedicated Server · Server Authority · Client-Side Prediction · Unreal Replication · Photon · Netcode for GameObjects · Godot High-Level Multiplayer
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

## Engines

### Godot 4 (aka Godot)
*Engines: godot · Layer: rendering, scripting, data, editor · AI access: text*
Free, open-source 2D and 3D engine built from a Godot Scene Tree of nodes, scripted in GDScript: https://docs.godotengine.org/en/stable/getting_started/introduction/index.html
**Use:** 2D, HD-2D and stylized 3D; projects an AI builds from the files
**AI view:** the most AI-friendly: scenes (tscn), resources (tres vs res) and scripts are all short, readable text
**Combos:** Godot 4 Keywords, GDScript, Godot Scene Tree, tscn, tres vs res, TileMapLayer, Godot High-Level Multiplayer, Blender in Game Engines

### HTML5 Web Games (aka Web Games, Browser Games, HTML Games)
*Engines: web · Layer: rendering, scripting · AI access: text*
Browser games in HTML and JavaScript, drawn on a Canvas with WebGL or WebGPU: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
**Use:** quick prototypes, game jams, games shared by link
**AI view:** all text: one HTML file can be the whole game
**Combos:** Web Keywords, Canvas, WebGL, WebGPU, WebAssembly, Three.js, PixiJS, React, JavaScript

### Unity (aka Unity 6)
*Engines: unity · Layer: rendering, scripting, editor · AI access: mixed*
2D and 3D engine with C# scripts, Prefabs and a choice of render pipelines: https://docs.unity3d.com/Manual/index.html
**Use:** 2D or 3D for PC, mobile and consoles
**AI view:** mixed: C# is text; scenes and prefabs are long Unity YAML Scenes tied together by meta files; Unity MCP lets an AI work in the editor
**Settings:** Asset Serialization: Force Text · Visible Meta Files
**Combos:** Unity 6 Keywords, C#, Prefabs, Unity YAML Scenes, meta files, Unity MCP, URP vs HDRP, Photon, Netcode for GameObjects

### Unreal Engine 5 (aka Unreal, UE5)
*Engines: unreal · Layer: rendering, lighting, scripting, editor · AI access: binary*
Epic's 3D engine for the highest visual fidelity, with Nanite and Lumen: https://dev.epicgames.com/documentation/en-us/unreal-engine/
**Use:** high-end 3D and big worlds
**AI view:** hard for AI: levels, assets and Blueprints are binary uasset files; only Unreal C++ is text. an experimental MCP plugin (5.8) lets an AI work in the editor; Unreal Engine 6 moves gameplay to Verse
**Combos:** Unreal Engine 5 Keywords, Nanite, Lumen, Blueprints, Unreal C++, Verse, Unreal Replication, uasset

## Techniques

### 2D Draw Order (aka Y-Sort, Sorting Layers, Depth Sorting)
*Engines: unreal, unity, godot, web · Layer: rendering*
Which sprite draws in front, useful for top-down and isometric depth: https://docs.godotengine.org/en/stable/classes/class_canvasitem.html
**Use:** characters walking behind and in front of props
**In each engine:** Unreal: Translucency Sort Policy: Sort Along Axis · Unity: Sorting Layers, Order in Layer, Sorting Group, Transparency Sort Mode: Custom Axis · Godot: Y Sort Enabled, z_index · Web: PixiJS zIndex with sortableChildren
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### 2D Lighting (aka 2D Lights, Normal-Mapped Sprites)
*Engines: unreal, unity, godot, web · Layer: lighting*
Real-time lights and shadows on 2D sprites, useful for mood in 2D and HD-2D: https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html
**Use:** day and night, torches, normal-mapped sprites
**In each engine:** Unreal: Lit Sprite Material (normal-mapped sprites lit by Lumen) · Unity: 2D Renderer with Light 2D, Shadow Caster 2D and secondary textures (_NormalMap) · Godot: PointLight2D, DirectionalLight2D, LightOccluder2D, CanvasTexture for normal maps, CanvasModulate · Web: PixiJS filters or custom shaders
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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

### Decals (aka Decal)
*Engines: unreal, unity, godot, web · Layer: rendering*
Projected detail like dirt, cracks and signs on top of surfaces, useful for variety without new textures: https://docs.godotengine.org/en/stable/tutorials/3d/using_decals.html
**Use:** breaking up repeated surfaces, bullet holes, footprints
**In each engine:** Unreal: DBuffer Decals · Unity: Decal Renderer Feature · Godot: Decal node · Web: Three.js DecalGeometry
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### Global Illumination (aka GI, Bounce Lighting)
*Engines: unreal, unity, godot, web · Layer: lighting*
Bounced light between surfaces, useful for 3D scenes that look grounded: https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html
**Use:** baked for static scenes, real-time for moving light
**In each engine:** Unreal: Lumen (Lumen Lite in 5.8), baked lightmaps, Volumetric Lightmap · Unity: Surface Cache GI (real-time, 6.7), Adaptive Probe Volumes, Progressive GPU Lightmapper · Godot: SDFGI, VoxelGI, LightmapGI · Web: baked lightmaps and PMREM environment lighting in Three.js
**Combos:** Lumen, URP vs HDRP, Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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

### GPU Instancing and Batching (aka Instancing, Batching, Draw Calls)
*Engines: unreal, unity, godot, web · Layer: rendering*
Drawing many copies of a mesh or sprite in few draw calls, useful for grass, crowds, props and bullets: https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html
**Use:** anything repeated hundreds or thousands of times
**In each engine:** Unreal: Nanite, Instanced Static Mesh / HISM · Unity: SRP Batcher, GPU Resident Drawer, BatchRendererGroup · Godot: MultiMeshInstance3D / MultiMeshInstance2D · Web: Three.js InstancedMesh, mergeGeometries, drei Instances; PixiJS ParticleContainer
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### Graphics APIs (aka RHI, Rendering Backend)
*Engines: unreal, unity, godot, web · Layer: rendering, build*
The GPU API underneath each engine, useful for knowing what runs where: https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html
**Use:** choosing platforms and renderers
**In each engine:** Unreal: RHI over DirectX 12, Vulkan, Metal · Unity: DirectX 11/12, Vulkan, Metal, WebGL 2 and WebGPU for web · Godot: RenderingDevice (Vulkan, Direct3D 12, Metal) for Forward+ and Mobile, OpenGL / WebGL 2 for Compatibility · Web: WebGL, WebGPU
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### Import Collision Shapes (aka Collision Prefixes, UCX)
*Engines: unreal, unity, godot, web · Layer: physics, build*
Marking collision meshes in the model file so the engine builds collision on import: https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.html
**Use:** levels and props modelled in Blender
**In each engine:** Unreal: name prefixes UCX_ (convex), UBX_ (box), USP_ (sphere) · Godot: name suffixes like -col and -colonly · Unity: Generate Colliders on import or a Mesh Collider · Web: build colliders in Rapier or use three-mesh-bvh
**Combos:** Blender in Game Engines, Blender Keywords, Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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

### Normal Maps (aka MikkTSpace, Normal Map)
*Engines: unreal, unity, godot, web, any · Layer: art, rendering*
Surface detail baked into a texture, useful for high-poly look on low-poly meshes: https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html
**Use:** bake from high to low poly in Blender with MikkTSpace tangents so all engines shade it the same
**In each engine:** Unreal: DirectX-style (green channel down) · Unity, Godot, Blender, glTF and Three.js: OpenGL-style (green up); flip the green channel when moving maps to or from Unreal
**Combos:** Blender Keywords, Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### Occlusion Culling (aka Culling)
*Engines: unreal, unity, godot, web · Layer: rendering*
Skipping objects hidden behind others, useful for dense levels and cities: https://docs.godotengine.org/en/stable/tutorials/3d/occlusion_culling.html
**Use:** indoor levels and towns with lots of blocking walls
**In each engine:** Unreal: on by default, with Nanite's own culling · Unity: GPU Occlusion Culling (with GPU Resident Drawer) · Godot: OccluderInstance3D (baked occluders) · Web: frustum culling only, unless you add your own
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### ORM Channel Packing (aka ORM, Channel Packing)
*Engines: unreal, unity, godot, web, any · Layer: art, rendering*
Packing AO, roughness and metallic into one texture's channels, useful for fewer texture reads and cross-engine assets: https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html
**Use:** PBR materials exported from Blender or a texturing app
**In each engine:** Unreal: ORM (R = AO, G = Roughness, B = Metallic) · Godot: ORMMaterial3D, same layout · Web/glTF: occlusion R, roughness G, metallic B · Unity URP: different, Metallic map with R = Metallic and A = Smoothness (1 minus roughness), AO as its own map · Blender: save packed maps as linear, albedo as sRGB
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### Pixel Art Setup (aka Pixel Perfect, Nearest Filtering)
*Engines: unreal, unity, godot, web · Layer: rendering, art*
The settings that keep pixel art crisp and steady, useful for 2D and HD-2D games: https://docs.godotengine.org/en/stable/tutorials/rendering/multiple_resolutions.html
**Use:** any game with pixel-art sprites or textures
**In each engine:** Unreal: nearest texture filtering, PPU (pixels per unit), OrthoWidth · Unity: Pixel Perfect Camera, Point filter mode · Godot: Texture Filter Nearest, Snap 2D Transforms to Pixel, viewport stretch mode · Web: PixiJS scaleMode 'nearest' + roundPixels; Canvas imageSmoothingEnabled = false
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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
**Combos:** Blender Keywords, Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### Shadow Maps (aka Shadows, VSM, Cascaded Shadow Maps)
*Engines: unreal, unity, godot, web · Layer: lighting*
How each engine draws real-time shadows, useful for picking shadow settings per platform: https://docs.godotengine.org/en/stable/tutorials/3d/lights_and_shadows.html
**Use:** any lit 3D scene; tune resolution and cascades for the camera distance
**In each engine:** Unreal: Virtual Shadow Maps (VSM), ray-traced shadows · Unity: shadow atlas up to 8192, directional cascades 1 to 4, soft shadows (PCF), Shadowmask for mixed lighting · Godot: DirectionalLight3D PSSM 4 splits, soft shadows (PCSS-style), AreaLight3D soft shadows (4.7) · Web: Three.js shadow maps on lights (PCF soft)
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### Sprite Animation (aka Flipbook, 2D Animation)
*Engines: unreal, unity, godot, web · Layer: animation*
Frame-by-frame and skeletal 2D animation, useful for characters and effects: https://docs.godotengine.org/en/stable/tutorials/2d/2d_sprite_animation.html
**Use:** 2D characters, NPCs, VFX
**In each engine:** Unreal: PaperFlipbook, PaperZD state machines · Unity: Animator + 2D Animation (Sprite Skin, PSD Importer) · Godot: AnimatedSprite2D + SpriteFrames, AnimationPlayer, Skeleton2D · Web: PixiJS AnimatedSprite, Spine · drawing: Blender Grease Pencil
**Combos:** Blender Keywords, Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

### Unit Scale (aka Scale, Units)
*Engines: unreal, unity, godot, web, any · Layer: build, art*
How big one unit is in each engine, useful for models that import at the right size: https://docs.godotengine.org/en/stable/tutorials/3d/introduction_to_3d.html
**Use:** set it once in Blender and every export lands at the right size
**In each engine:** Unreal: 1 unit = 1 cm · Unity: 1 unit = 1 m · Godot: 1 unit = 1 m · glTF and Three.js: 1 m · Blender: work in meters and apply transforms (scale 1, rotation 0) before export
**Combos:** Blender in Game Engines, Blender Keywords, Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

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
**Combos:** Unreal Engine 5 Keywords, Unity 6 Keywords, Godot 4 Keywords, Web Keywords

## Languages

### Blueprints (aka Blueprint, BP, Visual Scripting)
*Engines: unreal · Layer: scripting · AI access: binary*
Unreal's node-based visual scripting: https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprints-visual-scripting-in-unreal-engine
**Use:** designers wiring gameplay in the editor
**AI view:** the worst format for AI: stored inside binary uasset files, so it can't be read or edited from the files. Being replaced by Verse in Unreal Engine 6
**Combos:** Unreal Engine 5, uasset, Verse

### C# (aka CSharp, C Sharp)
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

### Blender (aka bpy)
*Engines: any · Layer: art, animation · AI access: mixed*
Free 3D app for modelling, rigging and animation, scriptable with Python (bpy): https://docs.blender.org/api/current/index.html
**Use:** 3D models and animation for any engine
**AI view:** .blend is binary, but an AI can build and change models with bpy scripts, also headless (`blender --background --python script.py`)
**In each engine:** see Blender in Game Engines
**Combos:** Blender Keywords, Blender in Game Engines, Cascadeur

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
