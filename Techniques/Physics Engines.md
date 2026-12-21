---
type: technique
engines: [unreal, unity, godot, web]
layer: [physics]
aliases: [Physics, Jolt, Chaos, Rapier]
combos: ["[[Unreal Engine 5 Keywords]]", "[[Unity 6 Keywords]]", "[[Godot 4 Keywords]]", "[[Web Keywords]]"]
---
Which physics engine each stack uses, useful for knowing what behaves the same where: https://docs.godotengine.org/en/stable/tutorials/physics/using_jolt_physics.html
**Use:** picking settings and knowing what's deterministic
**In each engine:** Unreal: Chaos · Unity: PhysX (3D), Box2D (2D) · Godot: Jolt (default 3D since 4.6), Godot Physics 2D · Web: Rapier (WebAssembly, deterministic option)
