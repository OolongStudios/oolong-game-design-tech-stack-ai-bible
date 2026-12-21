---
type: technique
engines: [unreal, unity, godot, web]
layer: [rendering]
aliases: [Instancing, Batching, Draw Calls]
---
Drawing many copies of a mesh or sprite in few draw calls, useful for grass, crowds, props and bullets: https://docs.godotengine.org/en/stable/tutorials/performance/using_multimesh.html
**Use:** anything repeated hundreds or thousands of times
**In each engine:** [[Unreal Engine 5|Unreal]]: [[Nanite]], Instanced Static Mesh / HISM · [[Unity]]: SRP Batcher, GPU Resident Drawer, BatchRendererGroup · [[Godot 4|Godot]]: MultiMeshInstance3D / MultiMeshInstance2D · [[HTML5 Web Games|Web]]: Three.js InstancedMesh, mergeGeometries, drei Instances; PixiJS ParticleContainer
