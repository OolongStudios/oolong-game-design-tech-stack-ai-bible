---
type: technique
engines: [unreal, unity, godot, web]
layer: [physics]
aliases: [Physics, Jolt, Chaos, Rapier]
---
Which physics engine each stack uses, useful for knowing what behaves the same where: https://docs.godotengine.org/en/stable/tutorials/physics/using_jolt_physics.html
**Use:** picking settings and knowing what's deterministic
**In each engine:** [[Unreal Engine 5|Unreal]]: Chaos · [[Unity]]: PhysX (3D), Box2D (2D) · [[Godot 4|Godot]]: Jolt (default 3D since 4.6), Godot Physics 2D · [[HTML5 Web Games|Web]]: Rapier (WebAssembly, deterministic option)
