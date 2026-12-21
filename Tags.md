# Tags

The allowed values for each property. To add one, add a row here, then use it in notes. `tools/build.py` rejects any value that isn't listed.

## type

| Value | Meaning |
|---|---|
| `keywords` | A keyword sheet for one engine or tool: its named features and settings, each with a few words on what it is |
| `engine` | A game engine or way of making games: Unreal, Unity, Godot, web games |
| `technique` | A named technology or keyword for a job: Nanite, Lumen, client-side prediction, prefabs |
| `language` | A programming or scripting language, visual scripting included |
| `file-format` | A file type an engine saves its work in, and how readable it is |
| `pipeline` | How work moves between tools: importing, exporting, building, cooking |
| `tool` | An app used to make games, outside the engine: Blender, Cascadeur |
| `game-example` | A shipped game and the stack it was made with |
| `reference` | A resource to consult: official docs, roadmaps, sites |
| `recipe` | A tested combo of notes for a job |
| `utility` | A small ready-made tool (script plus examples) |

## engines

Which engines a note applies to. A note can list several.

| Value | Meaning |
|---|---|
| `unreal` | Unreal Engine (UE5, UEFN, UE6) |
| `unity` | Unity |
| `godot` | Godot |
| `web` | Browser games: HTML, JavaScript, Canvas, WebGL, WebGPU |
| `any` | Not tied to one engine |

## layer

Which part of the stack it is.

| Value | Meaning |
|---|---|
| `rendering` | Drawing the picture: geometry, materials, render pipelines |
| `lighting` | Lights, shadows, global illumination |
| `scripting` | Gameplay code and visual scripting |
| `data` | How scenes, objects and settings are stored |
| `networking` | Multiplayer |
| `physics` | Collision and simulation |
| `animation` | Characters and motion |
| `art` | Making models, textures and other assets |
| `ui` | Menus and HUD |
| `audio` | Sound and music |
| `build` | Importing, compiling, packaging, platforms |
| `editor` | The engine's editor and its tooling |
| `ai-tooling` | Ways for an AI to work inside the engine or tool, like MCP servers |

## ai-access

How well an AI can read and change it straight from the files. Needed on engine, language and file-format notes; optional elsewhere.

| Value | Meaning |
|---|---|
| `text` | Plain, readable text: an AI can read, diff and write it |
| `mixed` | Partly text, partly binary or hard to follow |
| `binary` | Binary or editor-only: an AI can't read or edit it from the files |
