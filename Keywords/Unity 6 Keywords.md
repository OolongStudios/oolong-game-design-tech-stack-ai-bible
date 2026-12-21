---
type: keywords
engines: [unity]
layer: [rendering, lighting, build]
aliases: [Unity Keywords, Unity 6.7 Keywords]
combos: ["[[Unity]]", "[[URP vs HDRP]]", "[[Prefabs]]", "[[Unity MCP]]"]
---
Keyword sheet for Unity 6.7 LTS with URP, 3D and 2D, for prompts and planning: https://docs.unity3d.com/Manual/index.html
Built-In Render Pipeline is deprecated (since 6.5) and HDRP gets no new features; URP is where Unity is adding features.

**3D · Pipeline, batching and culling**
See: [[GPU Instancing and Batching]] · [[Occlusion Culling]] · [[Graphics APIs]]
- URP, Universal Render Pipeline (the main render pipeline; see [[URP vs HDRP]])
- Forward+ (clustered forward; no per-object light limit)
- Deferred+ (clustered deferred path)
- Render Graph (pass-level resource and render target management)
- SRP Batcher (fast batching of shader constant buffers)
- GPU Resident Drawer (automatic GPU instanced drawing)
- BatchRendererGroup, BRG (low-level instanced batch API)
- GPU Occlusion Culling (Hi-Z depth buffer culling)

**3D · Lighting, GI and shadows**
See: [[Global Illumination]] · [[Shadow Maps]] · [[Volumetric Fog]]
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
See: [[Shader Languages]] · [[ORM Channel Packing]] · [[Normal Maps]] · [[Decals]] · [[Upscaling and Anti-Aliasing]] · [[Tone Mapping]]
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
See: [[Pixel Art Setup]] · [[Sprite Animation]] · [[2D Lighting]] · [[2D Draw Order]] · [[TileMapLayer]]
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
- [[Unity MCP]] (MCP server in the AI Assistant package)
