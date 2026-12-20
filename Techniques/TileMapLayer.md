---
type: technique
engines: [godot]
layer: [data, editor]
aliases: [Godot TileMap, Tile Map Layer]
combos: ["[[Godot 4]]", "[[tres vs res]]"]
---
Godot's 2D tile grid node (Godot 4.3 and later): one node per layer, painted with tiles from a TileSet that can carry collision, navigation and custom data.
**Use:** 2D levels on a grid: platformers, top-down maps, terrain with auto-tiling
**Not for:** Godot 4.2 or older (they use the deprecated TileMap node with layers inside it); freeform 2D art → Sprite2D and Polygon2D
**In each engine:** Godot: TileMapLayer · Unity: Tilemap with Tile Palette · Unreal: Paper2D tile maps (little used) · Web: draw tiles to a [[Canvas]] or use a library
