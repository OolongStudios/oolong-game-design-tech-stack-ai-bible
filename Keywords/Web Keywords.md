---
type: keywords
engines: [web]
layer: [rendering, build]
aliases: [HTML5 Keywords, Three.js Keywords, PixiJS Keywords]
combos: ["[[HTML5 Web Games]]", "[[Three.js]]", "[[PixiJS]]", "[[Canvas]]", "[[WebGPU]]", "[[React]]"]
---
Keyword sheet for browser games: Three.js / React Three Fiber in 3D, PixiJS / Canvas 2D in 2D: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API

**3D · Three.js and React Three Fiber**
See: [[Three.js]] · [[React]] · [[WebGPU]] · [[GPU Instancing and Batching]] · [[Tone Mapping]] · [[Physics Engines]]
- WebGPURenderer (WebGPU, falls back to WebGL 2)
- Compute shaders ([[WebGPU]] GPU compute)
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
See: [[PixiJS]] · [[Canvas]] · [[Pixel Art Setup]] · [[Sprite Animation]]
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
