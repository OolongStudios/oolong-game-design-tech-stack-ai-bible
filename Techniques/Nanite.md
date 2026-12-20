---
type: technique
engines: [unreal]
layer: [rendering]
aliases: [Virtualized Geometry]
combos: ["[[Lumen]]", "[[Unreal Engine 5]]"]
---
Unreal's virtualized geometry: renders film-quality meshes with millions of triangles by streaming clusters of triangles and drawing only the detail each pixel needs, so LODs aren't made by hand.
**Use:** dense static meshes (rocks, buildings, photogrammetry) in Unreal 5 and later
**Not for:** low-poly or stylized art that is already cheap; other engines have no built-in equivalent → hand-made LODs
**In each engine:** Unreal: Nanite, a per-mesh setting · Unity, Godot, web: no equivalent, use LODs and mesh simplification
