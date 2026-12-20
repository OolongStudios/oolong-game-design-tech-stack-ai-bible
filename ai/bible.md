# Game Design Tech Stack AI Bible

Use these terms exactly as defined here, including their Settings.
Each note says which engines it applies to and how readable it is for an AI (ai-access: text, mixed or binary).
If you use a technology or technique that isn't defined here, say so.

## Recipes

### Online Co-op for 2 to 16 Players (aka Co-op Multiplayer)
*Engines: unreal, unity, godot · Layer: networking*
Small online co-op where friends join one host, with controls that feel instant.
**Use:** Listen Server vs Dedicated Server · Server Authority · Client-Side Prediction · Unreal Replication · Photon · Netcode for GameObjects · Godot High-Level Multiplayer
**Settings:** one player hosts (listen server) · the host is the authority for shared state · predict only the local player's movement · interpolate everyone else · pick the engine's own system first (Unreal: Replication; Unity: Netcode for GameObjects, or Photon Fusion for fast action; Godot: high-level multiplayer with ENet)

### Pick an Engine for an AI-Built Game (aka Engine Choice)
*Engines: any · Layer: build*
Choose the engine by how much of the work an AI will do from the files.
**Use:** Godot 4 · Unity · Unreal Engine 5 · HTML5 Web Games · tscn · tres vs res · Unity MCP · Blueprints · Verse
**Settings:** quick prototype → one HTML file · AI does most of the work → Godot 4 (all text) · Unity needs Force Text and works best with Unity MCP · Unreal: keep logic in C++, avoid Blueprints, expect better AI support with Verse and MCP in Unreal Engine 6 · top-end visuals beat AI-friendliness → Unreal

## Engines

### Godot 4 (aka Godot)
*Engines: godot · Layer: rendering, scripting, data, editor · AI access: text*
Free, open-source 2D and 3D engine where everything is a node in the Godot Scene Tree, scripted mostly in GDScript.
**Use:** 2D and stylized 3D; small teams; projects an AI should build and edit straight from the files
**Not for:** top-end photoreal 3D → Unreal Engine 5
**AI view:** the easiest of the big engines for an AI. Scenes (tscn), resources (tres vs res) and project.godot are short, readable text, and GDScript is plain text, so an AI can read, diff and write almost the whole project without opening the editor
**Settings:** save resources as .tres, not .res · keep settings in exported variables and .tres resources so they can be edited as text
**Combos:** GDScript, Godot Scene Tree, tscn, tres vs res, TileMapLayer, Godot High-Level Multiplayer, Blender in Game Engines

### HTML5 Web Games (aka Web Games, Browser Games, HTML Games)
*Engines: web · Layer: rendering, scripting · AI access: text*
Games that run in a web browser: HTML and JavaScript drawing to a Canvas with its 2D API, WebGL or WebGPU, often through a library like Three.js or PixiJS.
**Use:** fast prototypes (an AI can write a whole game in one HTML file), game jams, anything shared by a link
**Not for:** big 3D games with heavy assets → an engine with a web export (WebAssembly)
**AI view:** all text. One HTML file can hold the whole game, and it runs by opening the file; nothing to compile or import
**Settings:** one file for prototypes · requestAnimationFrame for the game loop · scale the canvas by devicePixelRatio for sharp pixels
**Combos:** Canvas, WebGL, WebGPU, WebAssembly, Three.js, PixiJS, React, JavaScript

### Unity (aka Unity 6)
*Engines: unity · Layer: rendering, scripting, editor · AI access: mixed*
Unity Technologies' 2D and 3D engine: C# scripts on GameObjects, Prefabs for reusable objects, and a choice of render pipelines (URP vs HDRP).
**Use:** 2D or 3D across PC, mobile and consoles; mid-size teams; projects that lean on the Asset Store
**Not for:** top-end fidelity → Unreal Engine 5; a fully text-first AI workflow → Godot 4
**AI view:** mixed. C# is plain text; scenes and prefabs can be saved as text (Unity YAML Scenes) but are long and linked by GUIDs in meta files; many imported assets are binary. Unity MCP lets an AI agent work inside the editor
**Settings:** Project Settings > Editor > Asset Serialization: Force Text · Version Control: Visible Meta Files · commit .meta files with their assets
**Combos:** C#, Prefabs, Unity YAML Scenes, meta files, Unity MCP, URP vs HDRP, Photon, Netcode for GameObjects

### Unreal Engine 5 (aka Unreal, UE5)
*Engines: unreal · Layer: rendering, lighting, scripting, editor · AI access: binary*
Epic's 3D engine, built for the highest visual fidelity: Nanite geometry and Lumen lighting, with gameplay in Unreal C++ and Blueprints.
**Use:** high-end 3D where looks matter most; big worlds; teams that work by hand in the editor
**Not for:** a game an AI should build and edit from the files → Godot 4; small 2D or browser games → HTML5 Web Games
**AI view:** the hardest of the big engines for an AI today. Levels, assets and Blueprints live in binary uasset files an AI can't read or diff; only C++ source is text, and much of the setup sits in Blueprint subclasses and editor settings
**Coming:** Unreal Engine 6 merges UE5 and UEFN, moves gameplay programming to Verse, keeps Blueprints only in early versions before deprecating them, and exposes engine features over MCP; early access is targeted for the end of 2027 (Epic, State of Unreal, June 2026)
**Combos:** Nanite, Lumen, Blueprints, Unreal C++, Verse, Unreal Replication, uasset

## Techniques

### Canvas (aka HTML Canvas, Canvas 2D)
*Engines: web · Layer: rendering*
The HTML <canvas> element: a drawing surface on a web page, drawn with the 2D API, WebGL or WebGPU.
**Use:** every browser game draws into one (or a few stacked) canvases
**Not for:** menus and text-heavy UI → regular HTML elements on top, often built with React
**In each engine:** Web only; Unity, Godot and Unreal web exports also draw into a canvas
**Combos:** WebGL, HTML5 Web Games

### Client-Side Prediction (aka Prediction, Reconciliation)
*Engines: any · Layer: networking*
A client moves its own player at once from its inputs, then corrects (reconciles) when the server's answer arrives, so controls feel instant despite lag.
**Use:** with Server Authority for anything the player controls directly: movement, shooting
**Not for:** turn-based games or objects the player doesn't control (smooth those with interpolation instead)
**In each engine:** Unreal: the Character Movement Component predicts movement out of the box · Unity: Photon Fusion has prediction built in; Netcode for GameObjects needs it written by hand · Godot: write it yourself on top of Godot High-Level Multiplayer
**Combos:** Server Authority, Unreal Replication

### Global Illumination (aka GI, Bounce Lighting)
*Engines: unreal, unity, godot, web · Layer: lighting*
Light that bounces off surfaces to light other surfaces, instead of only direct light from each lamp.
**Use:** any 3D game that should look grounded; choose baked for static scenes and speed, real-time for moving light
**Not for:** flat or unlit stylized art
**In each engine:** Unreal: Lumen (real-time) or baked lightmaps · Unity: baked lightmaps and light probes, Adaptive Probe Volumes, real-time options in HDRP (URP vs HDRP) · Godot 4: LightmapGI (baked), VoxelGI (real-time, per area), SDFGI (real-time, large open scenes, Forward+ only) · Web (Three.js): baked lightmaps and environment maps; real-time GI is rare
**Combos:** Lumen, URP vs HDRP

### Godot High-Level Multiplayer (aka Godot Multiplayer, Godot Networking)
*Engines: godot · Layer: networking*
Godot's built-in multiplayer API: a multiplayer peer (ENet by default, also WebSocket and WebRTC) with @rpc functions, multiplayer authority per node, and MultiplayerSpawner and MultiplayerSynchronizer nodes.
**Use:** most Godot multiplayer, usually with one player hosting (Listen Server vs Dedicated Server)
**Not for:** prediction or lag compensation out of the box: write Client-Side Prediction yourself
**Settings:** ENetMultiplayerPeer.create_server(port) on the host, create_client(address, port) on others · set multiplayer authority on each player's node · Steam networking through the GodotSteam add-on
**Combos:** Listen Server vs Dedicated Server, Server Authority

### Godot Scene Tree (aka Scene Tree, Node Tree)
*Engines: godot · Layer: data, editor*
Godot's structure: a game is a tree of nodes, a scene is a saved branch of that tree, and scenes are instanced inside other scenes.
**Use:** everything in Godot: a player, a room and a whole level are all scenes
**Not for:** huge numbers of identical objects (bullets, grass) → MultiMesh or the servers API
**In each engine:** Godot: scenes as tscn text files · Unity's nearest idea is Prefabs · Unreal's is Actors with Components and Blueprint classes
**Combos:** Godot 4, tscn, Prefabs

### Listen Server vs Dedicated Server (aka Listen Server, Dedicated Server, Player-Hosted Server, Host Mode)
*Engines: any · Layer: networking*
Listen server: one player's game is also the server. Dedicated server: a separate headless program hosts the match.
**Use:** listen server for co-op and small groups (no server costs); dedicated for competitive games and big player counts
**Not for:** games that need no shared state → peer-to-peer or async
**In each engine:** Unreal: both built in (dedicated needs a source build of the engine) · Unity: host mode or a server build, with Unity Relay to get through home routers · Godot: one player hosts with ENet, or run the game headless (`--headless`) as a dedicated server
**Combos:** Server Authority

### Lumen (aka Lumen GI)
*Engines: unreal · Layer: lighting*
Unreal's fully dynamic Global Illumination and reflections: bounced light updates in real time with no lightmap baking.
**Use:** Unreal projects with moving lights, time of day or changing levels
**Not for:** low-end hardware or mobile → baked lighting (Global Illumination)
**In each engine:** Unreal: Lumen (project setting, default in new UE5 projects) · other engines: see Global Illumination
**Combos:** Nanite, Global Illumination, Unreal Engine 5

### Nanite (aka Virtualized Geometry)
*Engines: unreal · Layer: rendering*
Unreal's virtualized geometry: renders film-quality meshes with millions of triangles by streaming clusters of triangles and drawing only the detail each pixel needs, so LODs aren't made by hand.
**Use:** dense static meshes (rocks, buildings, photogrammetry) in Unreal 5 and later
**Not for:** low-poly or stylized art that is already cheap; other engines have no built-in equivalent → hand-made LODs
**In each engine:** Unreal: Nanite, a per-mesh setting · Unity, Godot, web: no equivalent, use LODs and mesh simplification
**Combos:** Lumen, Unreal Engine 5

### Netcode for GameObjects (aka NGO, Unity Netcode)
*Engines: unity · Layer: networking*
Unity's own multiplayer package: NetworkObject, NetworkVariable and RPCs, server-authoritative by default, used with Unity Relay and Lobby.
**Use:** small to mid-size Unity co-op and multiplayer without a third-party service
**Not for:** fast competitive games that need prediction out of the box → Photon Fusion
**In each engine:** Unity only · see Server Authority for the others
**Combos:** Photon, Server Authority

### Photon (aka Photon Fusion, PUN, Photon Quantum)
*Engines: unity · Layer: networking*
Exit Games' hosted networking for Unity: Fusion (server, host or shared mode, with prediction), PUN 2 (older and simpler) and Quantum (deterministic, rollback).
**Use:** Unity multiplayer without running your own servers; Fusion for action games
**Not for:** projects that can't depend on a paid cloud service at scale → Netcode for GameObjects
**In each engine:** Unity mainly (Photon also has SDKs for other platforms) · Unreal: Unreal Replication · Godot: Godot High-Level Multiplayer
**Combos:** Netcode for GameObjects, Client-Side Prediction

### PixiJS (aka Pixi, Pixi.js)
*Engines: web · Layer: rendering*
A fast 2D rendering library for the browser on WebGL or WebGPU: sprites, text and effects with a scene graph.
**Use:** 2D browser games and prototypes that outgrow the plain Canvas 2D API
**Not for:** 3D → Three.js
**In each engine:** Web only
**Combos:** WebGL, Canvas

### Prefabs (aka Prefab, Prefab Variant)
*Engines: unity · Layer: data, editor*
Unity's reusable GameObject templates: build an object once, place copies, and changes to the prefab update every copy, with per-copy overrides and nested or variant prefabs.
**Use:** anything placed more than once: enemies, pickups, props, UI pieces
**Not for:** one-off objects in a single scene
**In each engine:** Unity: prefabs (.prefab, Unity YAML Scenes) · Godot: any saved scene instanced into another (Godot Scene Tree) · Unreal: Blueprint classes, Level Instances and Packed Level Actors
**Combos:** Unity, Unity YAML Scenes, Godot Scene Tree

### React (aka ReactJS, react-three-fiber, R3F)
*Engines: web · Layer: ui*
A JavaScript library for building page UI from components; it updates only the parts of the page that changed, so the UI refreshes fast.
**Use:** menus, HUDs and tools around a web game; react-three-fiber writes Three.js scenes as React components
**Not for:** the per-frame game loop itself → draw in a Canvas with requestAnimationFrame
**In each engine:** Web only
**Combos:** Three.js, Canvas

### Server Authority (aka Server-Authoritative, Authoritative Server)
*Engines: any · Layer: networking*
The server decides what really happens (positions, hits, scores); clients send inputs and show the server's result.
**Use:** any online game where cheating or disagreement matters
**Not for:** small co-op among friends where trust is fine and simplicity wins → client authority
**In each engine:** Unreal: built in (Unreal Replication) · Unity: Netcode for GameObjects is server-authoritative by default; Photon Fusion has server, host and shared modes · Godot: decide per node with multiplayer authority (Godot High-Level Multiplayer)
**Combos:** Client-Side Prediction, Listen Server vs Dedicated Server

### Three.js (aka ThreeJS, three)
*Engines: web · Layer: rendering*
The most-used JavaScript 3D library: scenes, cameras, lights, materials and glTF loading on top of WebGL or WebGPU.
**Use:** 3D browser games and prototypes; load models exported from Blender as .glb
**Not for:** 2D games → PixiJS
**In each engine:** Web only; React projects use it through react-three-fiber (React)
**Combos:** WebGL, React, Blender in Game Engines

### TileMapLayer (aka Godot TileMap, Tile Map Layer)
*Engines: godot · Layer: data, editor*
Godot's 2D tile grid node (Godot 4.3 and later): one node per layer, painted with tiles from a TileSet that can carry collision, navigation and custom data.
**Use:** 2D levels on a grid: platformers, top-down maps, terrain with auto-tiling
**Not for:** Godot 4.2 or older (they use the deprecated TileMap node with layers inside it); freeform 2D art → Sprite2D and Polygon2D
**In each engine:** Godot: TileMapLayer · Unity: Tilemap with Tile Palette · Unreal: Paper2D tile maps (little used) · Web: draw tiles to a Canvas or use a library
**Combos:** Godot 4, tres vs res

### Unity MCP (aka Unity AI MCP)
*Engines: unity · Layer: ai-tooling, editor*
Unity's MCP (Model Context Protocol) server in the AI Assistant package (com.unity.ai.assistant, prerelease in 2026): lets an outside AI agent work in the Unity Editor.
**Use:** letting an AI manage scenes, assets and scripts and read the console without editing Unity YAML Scenes by hand
**Not for:** projects that must stay offline or locked down; the connection needs approval in Project Settings
**In each engine:** Unity: built-in MCP in the AI Assistant package · Unreal: MCP planned for Unreal Engine 6 · Godot: community MCP servers, though its text files are already easy to edit directly
**AI view:** turns Unity's hardest parts for an AI (scene wiring, references) into tool calls
**Combos:** Unity, Unity YAML Scenes

### Unreal Replication (aka Replication, UE Replication)
*Engines: unreal · Layer: networking*
Unreal's built-in, server-authoritative networking: the server copies (replicates) actors and their marked properties to clients, and code calls RPCs across the network.
**Use:** any multiplayer Unreal game
**Not for:** huge simulations with thousands of moving objects → Iris replication or custom networking
**Settings:** bReplicates on the actor · UPROPERTY(Replicated) or ReplicatedUsing=OnRep_ for properties · UFUNCTION(Server), (Client) or (NetMulticast) for RPCs · test with Play As Listen Server and several clients
**Combos:** Server Authority, Client-Side Prediction, Unreal Engine 5

### URP vs HDRP (aka URP, HDRP, Render Pipeline)
*Engines: unity · Layer: rendering*
Unity's two render pipelines: URP (Universal) for every platform and good speed, HDRP (High Definition) for high-end PC and console visuals.
**Use:** URP by default, including mobile, Switch and stylized games; HDRP only for high-fidelity PC or console projects
**Not for:** switching late: materials and shaders don't carry over between pipelines without conversion
**In each engine:** Unity only. Godot's nearest choice is its renderers (Forward+, Mobile, Compatibility); Unreal has one renderer with scalability settings
**Combos:** Unity, Global Illumination

### WebAssembly (aka WASM)
*Engines: web · Layer: build*
A compact binary code format browsers run at near-native speed; how compiled engines and C++, C# or Rust code run on the web.
**Use:** web exports from Unity and Godot; porting native code to the browser
**Not for:** small hand-written web games → plain JavaScript
**In each engine:** Unity: Web builds compile to WebAssembly · Godot: web export runs the engine as WebAssembly · Unreal: no official web export in UE5
**Combos:** HTML5 Web Games, WebGL

### WebGL (aka WebGL 2)
*Engines: web · Layer: rendering*
The browser's GPU drawing API (based on OpenGL ES), supported everywhere; used by Three.js, PixiJS and engine web exports.
**Use:** any 3D or fast 2D in the browser today
**Not for:** compute-heavy work or new projects that can require modern browsers → WebGPU
**In each engine:** Web: directly or through a library · Unity and Godot web exports render with WebGL 2
**Combos:** WebGPU, Canvas, Three.js

### WebGPU (aka Web GPU)
*Engines: web · Layer: rendering*
The newer browser GPU API, closer to Vulkan, Metal and Direct3D 12, with compute shaders.
**Use:** heavy rendering or GPU compute in the browser when the target browsers support it
**Not for:** the widest reach on older devices → WebGL
**In each engine:** Web: Three.js and others have WebGPU renderers · Unity has WebGPU support in newer versions (check the version's docs)
**Combos:** WebGL, Three.js

## Languages

### Blueprints (aka Blueprint, BP, Visual Scripting)
*Engines: unreal · Layer: scripting · AI access: binary*
Unreal's node-based visual scripting, stored inside uasset files.
**Use:** designers wiring gameplay in the editor without C++
**Not for:** anything an AI should read or write → Unreal C++ now, Verse in Unreal Engine 6
**AI view:** the worst format for an AI: binary inside .uasset, so it can't be read, diffed or merged from the files. Copying nodes gives a text clipboard format, but it is long and fragile. Epic plans to deprecate Blueprints after the early versions of Unreal Engine 6
**Combos:** Unreal Engine 5, uasset, Verse

### C# (aka CSharp, C Sharp)
*Engines: unity, godot · Layer: scripting · AI access: text*
Microsoft's typed, garbage-collected language: Unity's scripting language, and an option in Godot's .NET build.
**Use:** all Unity gameplay code; Godot projects that want C# tools and speed
**Not for:** Unreal → Unreal C++ or Verse
**AI view:** plain-text .cs files that AIs know well; in Unity, a script still has to be attached to objects in scenes or Prefabs, which live in Unity YAML Scenes
**Combos:** Unity, Prefabs

### GDScript (aka GD Script)
*Engines: godot · Layer: scripting · AI access: text*
Godot's own Python-like scripting language, built into the editor, with optional static types.
**Use:** nearly all Godot gameplay code
**Not for:** heavy number crunching → C# or C++ through GDExtension
**AI view:** plain-text .gd files, short and readable; type hints (`var speed: float`) help an AI catch its own mistakes
**Combos:** Godot 4, Godot Scene Tree

### JavaScript (aka JS, TypeScript, TS)
*Engines: web · Layer: scripting · AI access: text*
The browser's programming language; TypeScript is JavaScript with types, compiled to JavaScript.
**Use:** every web game, with or without a library like Three.js or PixiJS
**Not for:** heavy native code in the browser → WebAssembly
**AI view:** plain text that runs straight in the browser; one HTML file with a script tag is a complete game
**Combos:** HTML5 Web Games, Canvas

### Unreal C++ (aka UE C++)
*Engines: unreal · Layer: scripting · AI access: mixed*
C++ with Unreal's reflection macros (UCLASS, UPROPERTY, UFUNCTION) that expose classes and properties to the editor and Blueprints.
**Use:** core systems and performance-heavy gameplay in Unreal
**Not for:** quick iteration → Blueprints today, Verse in Unreal Engine 6
**AI view:** the source is text, but builds are slow, every class is a header plus a source file, and much of the real setup ends up in Blueprint subclasses and editor settings stored in binary uasset files
**Combos:** Unreal Engine 5, Blueprints

### Verse (aka Verse Lang)
*Engines: unreal · Layer: scripting · AI access: text*
Epic's programming language, used in UEFN (Unreal Editor for Fortnite) today and becoming the main gameplay language of Unreal Engine 6, with a new Scene Graph framework built on it.
**Use:** UEFN islands now; gameplay in Unreal Engine 6
**Not for:** UE5 projects (Verse runs in UEFN, not UE5) → Unreal C++ or Blueprints
**AI view:** plain-text source, so far friendlier to an AI than Blueprints; its failure contexts and transactions (failed code rolls back its changes) are unusual, so give an AI examples first
**Combos:** Unreal Engine 5, Blueprints

## File Formats

### meta files (aka .meta)
*Engines: unity · Layer: data · AI access: text*
The .meta file Unity writes next to every asset, holding its GUID and import settings.
**Use:** always commit them with their asset
**Not for:** editing by hand except import settings
**AI view:** text; when moving or renaming an asset, move its .meta file too, or every scene and prefab that points at it breaks
**Combos:** Unity, Unity YAML Scenes

### tres vs res (aka .tres, .res, Godot Resource)
*Engines: godot · Layer: data · AI access: text*
Godot resources (materials, data, settings) saved as text (.tres) or binary (.res).
**Use:** .tres for anything an AI or a person should edit: game data, tuning values, item lists, materials
**Not for:** big generated data like baked meshes, where binary .res is smaller
**AI view:** .tres is short text an AI can read and change, so put a game's settings in .tres resources and keep code reading from them
**Combos:** Godot 4, tscn

### tscn (aka .tscn, Godot Scene File)
*Engines: godot · Layer: data · AI access: text*
Godot's text scene format: a short list of nodes, their properties and the resources they use.
**Use:** every Godot scene; prefer it over binary .scn
**Not for:** settings shared by many scenes → tres vs res
**AI view:** readable and diffable; an AI can add nodes, change properties and wire signals by editing the file directly
**Combos:** Godot Scene Tree, tres vs res

### uasset (aka .uasset, .umap)
*Engines: unreal · Layer: data · AI access: binary*
Unreal's binary package format for every asset: meshes, materials, Blueprints, data tables; levels use .umap.
**Use:** everything inside an Unreal project's Content folder
**Not for:** source art (keep .blend, .fbx or textures outside Content and import them)
**AI view:** binary, can't be read, diffed or merged from the files; an AI has to work through the editor (Python editor scripting, and MCP in Unreal Engine 6) or through C++
**Combos:** Unreal Engine 5, Blueprints

### Unity YAML Scenes (aka .unity, .prefab, Unity YAML)
*Engines: unity · Layer: data · AI access: mixed*
Unity scenes (.unity), prefabs (.prefab) and many assets (.asset, .mat) saved as YAML text when Asset Serialization is set to Force Text.
**Use:** every Unity project that uses version control or AI help
**Not for:** hand-writing big scenes from scratch: let the editor or Unity MCP create them
**AI view:** text, but long and machine-shaped: objects point at each other by fileID numbers and at assets by GUIDs from meta files, so an AI can tweak values safely but should not invent references
**Combos:** Unity, Prefabs, meta files

## Pipelines

### Blender in Game Engines (aka .blend Import)
*Engines: unreal, unity, godot · Layer: art, build*
How each engine takes models from Blender.
**Use:** keep the .blend as the source file and let the engine import it where it can, so edits stay one step
**Not for:** web games → export glTF (.glb) for Three.js
**In each engine:** Godot 4: imports .blend directly by running Blender in the background to export glTF (set the Blender path in Editor Settings) · Unity: imports .blend directly by running Blender in the background (Blender must be installed); otherwise use FBX · Unreal: no .blend import, export FBX, glTF or USD
**AI view:** with direct .blend import, an AI can change a model with a bpy script and the engine picks it up on the next import
**Combos:** Blender, Godot 4, Unity, Unreal Engine 5

## Tools

### Blender (aka bpy)
*Engines: any · Layer: art, animation · AI access: mixed*
Free 3D app for modelling, sculpting, rigging, animation and rendering, with a full Python API (bpy).
**Use:** making and editing 3D models and animation for any engine
**Not for:** physics-aware character keyframing → Cascadeur
**AI view:** .blend files are binary, but an AI can do almost anything through bpy, also without a screen (`blender --background --python script.py`), so models can be built and changed from text scripts
**In each engine:** see Blender in Game Engines
**Combos:** Blender in Game Engines, Cascadeur

### Cascadeur (aka Cascadeur Animation)
*Engines: any · Layer: animation*
Keyframe character animation app with physics tools and AI-assisted posing (AutoPosing) that make hand-keyed motion look physically right.
**Use:** character animation like jumps, falls and fights, keyed by hand but physically believable
**Not for:** modelling or rigging from scratch → Blender
**AI view:** a desktop app worked by hand, with a Python scripting API inside it; animations go to engines as exported files such as FBX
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
