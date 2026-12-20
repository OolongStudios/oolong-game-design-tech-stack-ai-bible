---
type: file-format
engines: [unity]
layer: [data]
ai-access: text
aliases: [.meta]
combos: ["[[Unity]]", "[[Unity YAML Scenes]]"]
---
The .meta file next to every Unity asset, holding its GUID and import settings: https://docs.unity3d.com/Manual/AssetMetadata.html
**Use:** always commit and move them with their asset
**AI view:** text; a lost or mismatched .meta breaks every reference to the asset
