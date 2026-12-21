---
type: keywords
engines: [godot]
layer: [rendering, lighting, build]
aliases: [Godot Keywords, Godot 4.7 Keywords]
combos: ["[[Godot 4]]", "[[TileMapLayer]]", "[[Godot Scene Tree]]", "[[tres vs res]]"]
---
Keyword sheet for Godot 4.6 and 4.7, 3D and 2D, for prompts and planning: https://docs.godotengine.org/en/stable/

**3D · Renderer and geometry**
See: [[Graphics APIs]] · [[GPU Instancing and Batching]] · [[LOD and HLOD]] · [[Occlusion Culling]] · [[Physics Engines]] · [[Unit Scale]]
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
See: [[Global Illumination]] · [[Shadow Maps]] · [[Volumetric Fog]]
- SDFGI (real-time signed-distance-field GI for big scenes, Forward+)
- VoxelGI (voxel GI for a set area, real-time light changes)
- LightmapGI (baked lightmaps on the GPU)
- AreaLight3D (4.7: rectangular area lights with soft shadows)
- Soft shadows, PCSS-style (contact-hardening shadows)
- DirectionalLight3D PSSM 4 splits (cascaded shadow maps)
- ReflectionProbe (local box-projected reflections)
- VolumetricFog + FogVolume (volumetric fog boxes)

**3D · Materials, shaders and post**
See: [[Shader Languages]] · [[ORM Channel Packing]] · [[Normal Maps]] · [[Decals]] · [[Upscaling and Anti-Aliasing]] · [[Tone Mapping]]
- StandardMaterial3D / ORMMaterial3D (R = AO, G = Roughness, B = Metallic)
- .gdshader / VisualShader (shader code or node graph)
- Inline shader previews (4.7: in the text shader editor)
- Clearcoat, Anisotropy, Subsurface Scattering, Backlight, Parallax
- SSAO / SSIL / SSR (screen-space AO, indirect light and reflections)
- TAA + FSR 2.2 (temporal AA and upscaling)
- WorldEnvironment + ACES / AgX tonemapping (glow blends before tonemapping since 4.6)

**2D · TileMapLayer and CanvasItem**
See: [[Pixel Art Setup]] · [[Sprite Animation]] · [[2D Lighting]] · [[2D Draw Order]]
- [[TileMapLayer]] (one node per tile layer; replaces TileMap)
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
