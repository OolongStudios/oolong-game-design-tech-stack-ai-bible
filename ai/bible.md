# AI Game Design Tech Stack Bible

Use these terms exactly as defined here, including their Settings.
Each note says which engines it applies to and how readable it is for an AI (ai-access: text, mixed or binary).
If you use a technology or technique that isn't defined here, say so.

## Recipes

### Online Co-op for 2 to 16 Players (aka Co-op Multiplayer)
*Engines: unreal, unity, godot · Layer: networking*
Small online co-op where friends join one host, with controls that feel instant.
**Use:** Listen Server vs Dedicated Server · Server Authority · Client-Side Prediction · Unreal Replication · Photon · Netcode for GameObjects · Godot High-Level Multiplayer
**Settings:** one player hosts · the host is the authority · predict the local player, interpolate the rest · use the engine's own system first (Unreal: Replication; Unity: Netcode for GameObjects or Photon Fusion; Godot: high-level multiplayer with ENet)

### Pick an Engine for an AI-Built Game (aka Engine Choice)
*Engines: any · Layer: build*
Choose the engine by how much of the work an AI will do from the files.
**Use:** Godot 4 · Unity · Unreal Engine 5 · HTML5 Web Games · tscn · tres vs res · Unity MCP · Blueprints · Verse
**Settings:** prototype → one HTML file · AI does most of the work → Godot · Unity: Force Text plus Unity MCP · Unreal: C++ over Blueprints, Verse and MCP in Unreal Engine 6 · top-end visuals → Unreal

## Engines

### Godot 4 (aka Godot)
*Engines: godot · Layer: rendering, scripting, data, editor · AI access: text*
Free, open-source 2D and 3D engine built from a Godot Scene Tree of nodes, scripted in GDScript: https://docs.godotengine.org/en/stable/getting_started/introduction/index.html
**Use:** 2D, HD-2D and stylized 3D; projects an AI builds from the files
**AI view:** the most AI-friendly: scenes (tscn), resources (tres vs res) and scripts are all short, readable text
**Combos:** GDScript, Godot Scene Tree, tscn, tres vs res, TileMapLayer, Godot High-Level Multiplayer, Blender in Game Engines

### HTML5 Web Games (aka Web Games, Browser Games, HTML Games)
*Engines: web · Layer: rendering, scripting · AI access: text*
Browser games in HTML and JavaScript, drawn on a Canvas with WebGL or WebGPU: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
**Use:** quick prototypes, game jams, games shared by link
**AI view:** all text: one HTML file can be the whole game
**Combos:** Canvas, WebGL, WebGPU, WebAssembly, Three.js, PixiJS, React, JavaScript

### Unity (aka Unity 6)
*Engines: unity · Layer: rendering, scripting, editor · AI access: mixed*
2D and 3D engine with C# scripts, Prefabs and a choice of render pipelines: https://docs.unity3d.com/Manual/index.html
**Use:** 2D or 3D for PC, mobile and consoles
**AI view:** mixed: C# is text; scenes and prefabs are long Unity YAML Scenes tied together by meta files; Unity MCP lets an AI work in the editor
**Settings:** Asset Serialization: Force Text · Visible Meta Files
**Combos:** C#, Prefabs, Unity YAML Scenes, meta files, Unity MCP, URP vs HDRP, Photon, Netcode for GameObjects

### Unreal Engine 5 (aka Unreal, UE5)
*Engines: unreal · Layer: rendering, lighting, scripting, editor · AI access: binary*
Epic's 3D engine for the highest visual fidelity, with Nanite and Lumen: https://dev.epicgames.com/documentation/en-us/unreal-engine/
**Use:** high-end 3D and big worlds
**AI view:** hard for AI: levels, assets and Blueprints are binary uasset files; only Unreal C++ is text. Unreal Engine 6 moves gameplay to Verse and adds MCP
**Combos:** Nanite, Lumen, Blueprints, Unreal C++, Verse, Unreal Replication, uasset

## Techniques

### Canvas (aka HTML Canvas, Canvas 2D)
*Engines: web · Layer: rendering*
The HTML drawing surface every browser game draws into: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
**Use:** the game view; put menus in regular HTML on top
**In each engine:** Web: 2D API, WebGL or WebGPU · Unity and Godot web exports also draw into a canvas
**Combos:** WebGL, HTML5 Web Games

### Client-Side Prediction (aka Prediction, Reconciliation)
*Engines: any · Layer: networking*
The client moves its own player at once and corrects when the server answers, so controls feel instant: https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html
**Use:** with Server Authority for movement and shooting
**In each engine:** Unreal: built into the Character Movement Component · Unity: built into Photon Fusion, by hand in Netcode for GameObjects · Godot: by hand
**Combos:** Server Authority, Unreal Replication

### Global Illumination (aka GI, Bounce Lighting)
*Engines: unreal, unity, godot, web · Layer: lighting*
Bounced light between surfaces, useful for 3D scenes that look grounded: Godot https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/introduction_to_global_illumination.html · Unity https://docs.unity3d.com/Manual/Lightmappers.html
**Use:** baked for static scenes, real-time for moving light
**In each engine:** Unreal: Lumen or baked lightmaps · Unity: baked lightmaps, light probes, Adaptive Probe Volumes · Godot: LightmapGI (baked), VoxelGI, SDFGI · Web: baked lightmaps in Three.js
**Combos:** Lumen, URP vs HDRP

### Godot High-Level Multiplayer (aka Godot Multiplayer, Godot Networking)
*Engines: godot · Layer: networking*
Godot's built-in multiplayer: ENet (or WebSocket, WebRTC), @rpc functions, MultiplayerSpawner and MultiplayerSynchronizer: https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html
**Use:** most Godot multiplayer, usually with one player hosting
**In each engine:** Godot: ENetMultiplayerPeer, GodotSteam for Steam
**Combos:** Listen Server vs Dedicated Server, Server Authority

### Godot Scene Tree (aka Scene Tree, Node Tree)
*Engines: godot · Layer: data, editor*
Godot's tree of nodes, where scenes are saved branches you instance inside other scenes: https://docs.godotengine.org/en/stable/getting_started/step_by_step/nodes_and_scenes.html
**Use:** everything in Godot: players, rooms and whole levels are scenes
**In each engine:** Godot: scenes as tscn · Unity: Prefabs · Unreal: Actors with Components
**Combos:** Godot 4, tscn, Prefabs

### Listen Server vs Dedicated Server (aka Listen Server, Dedicated Server, Player-Hosted Server, Host Mode)
*Engines: any · Layer: networking*
Listen server: one player's game hosts. Dedicated server: a separate headless program hosts: https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine
**Use:** listen for co-op and small groups; dedicated for competitive games and big player counts
**In each engine:** Unreal: both built in · Unity: host mode or a server build, Unity Relay for home routers · Godot: one player hosts with ENet, or run headless as a server
**Combos:** Server Authority

### Lumen (aka Lumen GI)
*Engines: unreal · Layer: lighting*
Unreal's real-time Global Illumination and reflections, no baking: https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine
**Use:** moving lights, time of day, changing levels
**In each engine:** Unreal: Lumen · others: see Global Illumination
**Combos:** Nanite, Global Illumination, Unreal Engine 5

### Nanite (aka Virtualized Geometry)
*Engines: unreal · Layer: rendering*
Unreal's virtualized geometry, useful for film-quality meshes without hand-made LODs: https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine
**Use:** dense static meshes like rocks, buildings and scans
**In each engine:** Unreal: Nanite · Unity, Godot, Web: hand-made LODs
**Combos:** Lumen, Unreal Engine 5

### Netcode for GameObjects (aka NGO, Unity Netcode)
*Engines: unity · Layer: networking*
Unity's own multiplayer package, server-authoritative by default: https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@latest/
**Use:** Unity co-op and multiplayer without a third-party service
**In each engine:** Unity only · see Server Authority for the others
**Combos:** Photon, Server Authority

### Photon (aka Photon Fusion, PUN, Photon Quantum)
*Engines: unity · Layer: networking*
Hosted multiplayer for Unity: Fusion (with prediction), PUN 2 and Quantum: https://doc.photonengine.com/fusion/current/getting-started/fusion-intro
**Use:** Unity multiplayer without running your own servers
**In each engine:** Unity mainly · Unreal: Unreal Replication · Godot: Godot High-Level Multiplayer
**Combos:** Netcode for GameObjects, Client-Side Prediction

### PixiJS (aka Pixi, Pixi.js)
*Engines: web · Layer: rendering*
A fast 2D rendering library for the browser: https://pixijs.com/
**Use:** 2D browser games that outgrow the plain Canvas API
**In each engine:** Web only
**Combos:** WebGL, Canvas

### Prefabs (aka Prefab, Prefab Variant)
*Engines: unity · Layer: data, editor*
Unity's reusable object templates, useful for anything placed more than once: https://docs.unity3d.com/Manual/Prefabs.html
**Use:** enemies, pickups, props, UI pieces
**In each engine:** Unity: prefabs · Godot: a saved scene instanced in another (Godot Scene Tree) · Unreal: Blueprint classes and Level Instances
**Combos:** Unity, Unity YAML Scenes, Godot Scene Tree

### React (aka ReactJS, react-three-fiber, R3F)
*Engines: web · Layer: ui*
A JavaScript library that updates only the changed parts of a page, useful for fast menus and UI: https://react.dev/
**Use:** menus, HUDs and tools around a web game; react-three-fiber puts Three.js in React
**In each engine:** Web only
**Combos:** Three.js, Canvas

### Server Authority (aka Server-Authoritative, Authoritative Server)
*Engines: any · Layer: networking*
The server decides what really happens; clients send inputs and show the result: https://www.gabrielgambetta.com/client-server-game-architecture.html
**Use:** online games where cheating or disagreement matters
**In each engine:** Unreal: built in (Unreal Replication) · Unity: Netcode for GameObjects, Photon Fusion · Godot: multiplayer authority per node (Godot High-Level Multiplayer)
**Combos:** Client-Side Prediction, Listen Server vs Dedicated Server

### Three.js (aka ThreeJS, three)
*Engines: web · Layer: rendering*
The most-used JavaScript 3D library, on WebGL or WebGPU: https://threejs.org/docs/
**Use:** 3D browser games; load .glb models from Blender
**In each engine:** Web only
**Combos:** WebGL, React, Blender in Game Engines

### TileMapLayer (aka Godot TileMap, Tile Map Layer)
*Engines: godot · Layer: data, editor*
Godot's 2D tile grid node, useful for tilemaps and 2D or HD-2D games: https://docs.godotengine.org/en/stable/classes/class_tilemaplayer.html
**Use:** 2D levels on a grid: platformers, top-down maps, terrain with auto-tiling
**In each engine:** Godot: TileMapLayer · Unity: Tilemap with Tile Palette (https://docs.unity3d.com/Manual/Tilemap.html) · Unreal: Paper2D tile maps (little used) · Web: draw tiles to a Canvas or use a library
**Combos:** Godot 4, tres vs res

### Unity MCP (aka Unity AI MCP)
*Engines: unity · Layer: ai-tooling, editor*
Unity's MCP server, useful for letting an AI agent work inside the Unity Editor: https://docs.unity3d.com/Packages/com.unity.ai.assistant@2.0/manual/unity-mcp-overview.html
**Use:** scenes, assets, scripts and the console through tool calls instead of editing YAML
**In each engine:** Unity: AI Assistant package · Unreal: MCP planned for Unreal Engine 6 · Godot: community MCP servers
**Combos:** Unity, Unity YAML Scenes

### Unreal Replication (aka Replication, UE Replication)
*Engines: unreal · Layer: networking*
Unreal's built-in server-authoritative networking: replicated actors, properties and RPCs: https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine
**Use:** any multiplayer Unreal game
**In each engine:** Unreal: UPROPERTY(Replicated), UFUNCTION(Server), (Client), (NetMulticast)
**Combos:** Server Authority, Client-Side Prediction, Unreal Engine 5

### URP vs HDRP (aka URP, HDRP, Render Pipeline)
*Engines: unity · Layer: rendering*
Unity's two render pipelines: URP for every platform, HDRP for high-end visuals: https://docs.unity3d.com/Manual/render-pipelines.html
**Use:** URP by default; HDRP for high-fidelity PC and console
**In each engine:** Unity only · Godot picks a renderer (Forward+, Mobile, Compatibility) · Unreal has one renderer with scalability settings
**Combos:** Unity, Global Illumination

### WebAssembly (aka WASM)
*Engines: web · Layer: build*
Compiled code that runs in the browser at near-native speed; how engines run on the web: https://developer.mozilla.org/en-US/docs/WebAssembly
**Use:** Unity and Godot web exports; native code in the browser
**In each engine:** Unity and Godot: web export · Unreal: no official web export
**Combos:** HTML5 Web Games, WebGL

### WebGL (aka WebGL 2)
*Engines: web · Layer: rendering*
The browser's GPU drawing API, supported everywhere: https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API
**Use:** 3D or fast 2D in the browser
**In each engine:** Web: directly or through Three.js or PixiJS · Unity and Godot web exports use WebGL 2
**Combos:** WebGPU, Canvas, Three.js

### WebGPU (aka Web GPU)
*Engines: web · Layer: rendering*
The newer browser GPU API with compute shaders: https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API
**Use:** heavy rendering or GPU compute in the browser
**In each engine:** Web: Three.js has a WebGPU renderer
**Combos:** WebGL, Three.js

## Languages

### Blueprints (aka Blueprint, BP, Visual Scripting)
*Engines: unreal · Layer: scripting · AI access: binary*
Unreal's node-based visual scripting: https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprints-visual-scripting-in-unreal-engine
**Use:** designers wiring gameplay in the editor
**AI view:** the worst format for AI: stored inside binary uasset files, so it can't be read or edited from the files. Being replaced by Verse in Unreal Engine 6
**Combos:** Unreal Engine 5, uasset, Verse

### C# (aka CSharp, C Sharp)
*Engines: unity, godot · Layer: scripting · AI access: text*
Unity's scripting language, also in Godot's .NET build: https://docs.unity3d.com/Manual/ScriptingSection.html · Godot: https://docs.godotengine.org/en/stable/tutorials/scripting/c_sharp/index.html
**Use:** Unity gameplay code; Godot projects that want C#
**AI view:** plain-text .cs files AIs know well
**Combos:** Unity, Prefabs

### GDScript (aka GD Script)
*Engines: godot · Layer: scripting · AI access: text*
Godot's Python-like scripting language with optional types: https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_basics.html
**Use:** almost all Godot gameplay code
**AI view:** short plain-text .gd files; type hints help an AI catch mistakes
**Combos:** Godot 4, Godot Scene Tree

### JavaScript (aka JS, TypeScript, TS)
*Engines: web · Layer: scripting · AI access: text*
The browser's programming language (TypeScript adds types): https://developer.mozilla.org/en-US/docs/Web/JavaScript
**Use:** every web game
**AI view:** plain text that runs straight in the browser
**Combos:** HTML5 Web Games, Canvas

### Unreal C++ (aka UE C++)
*Engines: unreal · Layer: scripting · AI access: mixed*
C++ with Unreal's macros (UCLASS, UPROPERTY, UFUNCTION) for core gameplay: https://dev.epicgames.com/documentation/en-us/unreal-engine/programming-with-cplusplus-in-unreal-engine
**Use:** core systems and fast gameplay code in Unreal
**AI view:** text, but slow to build and tangled with Blueprint-only settings stored in binary uasset files
**Combos:** Unreal Engine 5, Blueprints

### Verse (aka Verse Lang)
*Engines: unreal · Layer: scripting · AI access: text*
Epic's programming language for UEFN today and Unreal Engine 6 gameplay next: https://dev.epicgames.com/documentation/en-us/fortnite/verse-language-get-started-in-unreal-editor-for-fortnite
**Use:** UEFN islands now; Unreal Engine 6 gameplay
**AI view:** plain text, far friendlier to AI than Blueprints
**Combos:** Unreal Engine 5, Blueprints

## File Formats

### meta files (aka .meta)
*Engines: unity · Layer: data · AI access: text*
The .meta file next to every Unity asset, holding its GUID and import settings: https://docs.unity3d.com/Manual/AssetMetadata.html
**Use:** always commit and move them with their asset
**AI view:** text; a lost or mismatched .meta breaks every reference to the asset
**Combos:** Unity, Unity YAML Scenes

### tres vs res (aka .tres, .res, Godot Resource)
*Engines: godot · Layer: data · AI access: text*
Godot resources as text (.tres) or binary (.res), useful for keeping game data and settings out of code: https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html
**Use:** .tres for data and tuning an AI or person edits; .res for big generated data
**AI view:** .tres is short text an AI can read and change
**Combos:** Godot 4, tscn

### tscn (aka .tscn, Godot Scene File)
*Engines: godot · Layer: data · AI access: text*
Godot's text scene file: https://docs.godotengine.org/en/stable/contributing/development/file_formats/tscn.html
**Use:** every Godot scene
**AI view:** readable text; an AI can add nodes and change properties directly
**Combos:** Godot Scene Tree, tres vs res

### uasset (aka .uasset, .umap)
*Engines: unreal · Layer: data · AI access: binary*
Unreal's binary file for every asset (levels are .umap): https://dev.epicgames.com/documentation/en-us/unreal-engine/
**Use:** everything in an Unreal project's Content folder
**AI view:** binary: an AI has to go through the editor or C++, not the files
**Combos:** Unreal Engine 5, Blueprints

### Unity YAML Scenes (aka .unity, .prefab, Unity YAML)
*Engines: unity · Layer: data · AI access: mixed*
Unity scenes, prefabs and assets saved as YAML text (Force Text): https://docs.unity3d.com/Manual/TextSceneFormat.html
**Use:** every Unity project with version control or AI help
**AI view:** text, but objects point to each other by IDs and GUIDs; an AI can change values but shouldn't invent references
**Combos:** Unity, Prefabs, meta files

## Pipelines

### Blender in Game Engines (aka .blend Import)
*Engines: unreal, unity, godot · Layer: art, build*
How each engine takes models from Blender: Godot https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html · Unity https://docs.unity3d.com/Manual/HOWTO-ImportObjectBlender.html
**Use:** keep the .blend as the source and let the engine import it
**In each engine:** Godot: imports .blend directly (needs Blender's path in Editor Settings) · Unity: imports .blend directly (needs Blender installed) · Unreal: no .blend import, export FBX, glTF or USD · Web: export .glb for Three.js
**Combos:** Blender, Godot 4, Unity, Unreal Engine 5

## Tools

### Blender (aka bpy)
*Engines: any · Layer: art, animation · AI access: mixed*
Free 3D app for modelling, rigging and animation, scriptable with Python (bpy): https://docs.blender.org/api/current/index.html
**Use:** 3D models and animation for any engine
**AI view:** .blend is binary, but an AI can build and change models with bpy scripts, also headless (`blender --background --python script.py`)
**In each engine:** see Blender in Game Engines
**Combos:** Blender in Game Engines, Cascadeur

### Cascadeur (aka Cascadeur Animation)
*Engines: any · Layer: animation*
Character animation app with physics tools and AI-assisted posing for natural motion: https://cascadeur.com/help
**Use:** hand-keyed character animation that looks physically right
**AI view:** worked by hand in the app; it has a Python scripting API
**Combos:** Blender

## References

### Godot Docs
*Engines: godot · Layer: editor*
Godot's official manual and class reference.
**Use:** exact node, property and file format details
**Link:** https://docs.godotengine.org/en/stable/
**Combos:** Godot 4

### MDN Canvas API
*Engines: web · Layer: rendering*
Mozilla's reference for the Canvas, WebGL and WebGPU browser APIs.
**Use:** exact browser API details for web games
**Link:** https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API
**Combos:** Canvas, WebGL

### The Road to UE 6
*Engines: unreal · Layer: scripting, ai-tooling*
Epic's June 2026 roadmap for Unreal Engine 6: one engine for UE5 and UEFN, Verse and Scene Graph for gameplay, MCP access, early access targeted for the end of 2027.
**Use:** checking what changes for Blueprints, C++ and Verse
**Link:** https://www.unrealengine.com/en-US/news/the-road-to-ue-6
**Combos:** Verse, Unreal Engine 5

### Unity Manual
*Engines: unity · Layer: editor*
Unity's official manual and scripting reference.
**Use:** exact component, setting and package details
**Link:** https://docs.unity3d.com/Manual/index.html
**Combos:** Unity

### Unreal Engine Docs
*Engines: unreal · Layer: editor*
Epic's official Unreal Engine documentation.
**Use:** exact feature, class and setting details
**Link:** https://dev.epicgames.com/documentation/en-us/unreal-engine
**Combos:** Unreal Engine 5
