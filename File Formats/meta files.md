---
type: file-format
engines: [unity]
layer: [data]
ai-access: text
aliases: [.meta]
combos: ["[[Unity]]", "[[Unity YAML Scenes]]"]
---
The .meta file Unity writes next to every asset, holding its GUID and import settings.
**Use:** always commit them with their asset
**Not for:** editing by hand except import settings
**AI view:** text; when moving or renaming an asset, move its .meta file too, or every scene and prefab that points at it breaks
