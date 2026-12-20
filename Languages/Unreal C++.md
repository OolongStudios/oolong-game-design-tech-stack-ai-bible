---
type: language
engines: [unreal]
layer: [scripting]
ai-access: mixed
aliases: [UE C++]
combos: ["[[Unreal Engine 5]]", "[[Blueprints]]"]
---
C++ with Unreal's reflection macros (UCLASS, UPROPERTY, UFUNCTION) that expose classes and properties to the editor and [[Blueprints]].
**Use:** core systems and performance-heavy gameplay in Unreal
**Not for:** quick iteration → [[Blueprints]] today, [[Verse]] in Unreal Engine 6
**AI view:** the source is text, but builds are slow, every class is a header plus a source file, and much of the real setup ends up in Blueprint subclasses and editor settings stored in binary [[uasset]] files
