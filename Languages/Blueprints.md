---
type: language
engines: [unreal]
layer: [scripting]
ai-access: binary
aliases: [Blueprint, BP, Visual Scripting]
combos: ["[[Unreal Engine 5]]", "[[uasset]]", "[[Verse]]"]
---
Unreal's node-based visual scripting, stored inside [[uasset]] files.
**Use:** designers wiring gameplay in the editor without C++
**Not for:** anything an AI should read or write → [[Unreal C++]] now, [[Verse]] in Unreal Engine 6
**AI view:** the worst format for an AI: binary inside .uasset, so it can't be read, diffed or merged from the files. Copying nodes gives a text clipboard format, but it is long and fragile. Epic plans to deprecate Blueprints after the early versions of Unreal Engine 6
