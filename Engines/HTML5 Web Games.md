---
type: engine
engines: [web]
layer: [rendering, scripting]
ai-access: text
aliases: [Web Games, Browser Games, HTML Games]
---
Browser games in HTML and JavaScript: Three.js or React Three Fiber in 3D, PixiJS or Canvas 2D in 2D: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
**Use:** quick prototypes, game jams, games shared by link
**AI view:** all text: one HTML file can be the whole game

## Code and platform
- [[JavaScript]]: all game code, TypeScript included
- [[React]]: UI and React Three Fiber scenes
- [[Canvas]]: the HTML element everything draws into
- [[WebGL]] · [[WebGPU]]: the browser's GPU APIs; WebGPU adds compute shaders
- [[WebAssembly]]: fast native code in the browser (physics, Unity and Godot web exports)
- [[Unit Scale|1 unit = 1 m]]: glTF and Three.js

## 3D (Three.js and React Three Fiber)
- [[Three.js|WebGPURenderer]]: WebGPU renderer that falls back to WebGL 2
- [[Shader Languages|TSL · GLSL ShaderMaterial]]: Three Shading Language node shaders, or custom vertex and fragment shaders
- **React Three Fiber + @react-three/drei**: Three.js in React, with Instances, Merged and PerformanceMonitor
- [[Blender in Game Engines|glTF 2.0 / .glb + GLTFLoader]]: the standard web 3D model format
- **Draco / Meshopt**: mesh compression
- **KTX2 / Basis Universal**: GPU-compressed textures, low memory
- **MeshStandardMaterial / MeshPhysicalMaterial**: PBR, with clearcoat and transmission
- [[ORM Channel Packing|glTF ORM]]: occlusion R, roughness G, metallic B
- [[Global Illumination|PMREMGenerator]]: prefiltered environment lighting; bake lightmaps for GI
- [[Shadow Maps|Light shadow maps]]: PCF soft shadows
- [[Tone Mapping|ACESFilmicToneMapping / AgXToneMapping]]: filmic tone curves
- [[GPU Instancing and Batching|InstancedMesh / mergeGeometries]]: fewer draw calls
- [[LOD and HLOD|THREE.LOD]]: hand-made LOD levels
- [[Decals|DecalGeometry]]: projected decals
- [[Volumetric Fog|Fog / FogExp2]]: distance fog, not volumetric
- [[World Streaming|Lazy-loaded .glb chunks]]: load parts of the world on demand
- **three-mesh-bvh**: fast raycasts and collision
- [[Physics Engines|Rapier]]: WebAssembly physics, 2D and 3D, deterministic option
- [[Upscaling and Anti-Aliasing|frameloop="demand" + capped dpr]]: render only when needed, cap the pixel ratio with `dpr={[1, 2]}`

## 2D (PixiJS v8 and Canvas 2D)
- [[PixiJS]]: WebGPU renderer that falls back to WebGL 2, with WGSL / GLSL custom shaders
- [[GPU Instancing and Batching|ParticleContainer]]: many sprites in one batch
- **Sprite / TilingSprite / NineSliceSprite**: the basic sprite types
- [[Sprite Animation|AnimatedSprite · Spine]]: frame animation and the Spine skeletal runtime
- **MeshPlane / MeshRope / PerspectiveMesh**: deformable 2D meshes
- **BitmapText**: fast atlas-based text
- **AssetPack · TexturePacker**: asset packing, compression and sprite sheet atlases
- [[2D Lighting|pixi-filters]]: displacement, CRT, glitch, shockwave, and custom light shaders
- [[2D Draw Order|zIndex + sortableChildren]]: draw order
- [[Pixel Art Setup|scaleMode 'nearest' + roundPixels]]: crisp pixel art; imageSmoothingEnabled = false in Canvas 2D
- **RenderTexture**: draw offscreen and reuse
- **devicePixelRatio scaling**: sharp canvas on high-DPI screens
- [[TileMapLayer|Tile maps]]: draw tiles to the canvas or use a library

## Docs
- [[MDN Canvas API]]
