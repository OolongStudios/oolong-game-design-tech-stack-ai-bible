# AI Game Design Tech Stack Bible

A vocabulary of game tech stacks for AIs that build games: engines, languages, named technologies (Nanite, Lumen, client-side prediction, prefabs), file formats and pipelines. The AI already knows most of these terms. Each note pins down what the term is, which engines use it and how, and how readable it is for an AI, so the AI picks the right technology for the job and doesn't improvise.

Sibling of the [Oolong AI Level Design Bible](https://github.com/OolongStudios/oolong-ai-level-design-bible), built the same way. See also the [Oolong AI Game Feel & Systems Bible](https://github.com/OolongStudios/oolong-ai-game-feel-systems-bible): why a game is fun, with exact starting values.

## Start here

- **Engines:** [[Godot 4]] · [[Unity]] · [[Unreal Engine 5]] · [[HTML5 Web Games]]
- **Tools:** [[Blender]] · [[Cascadeur]]
- **Recipes:** [[Pick an Engine for an AI-Built Game]] · [[HD-2D Game]] · [[Open World 3D]] · [[Online Co-op for 2 to 16 Players]] · [[Check a Godot Game Without Playing It]]
- **Utilities:** [[Screenshot Reviewer]]

Each engine page lists every feature of that engine by topic, and links each one to the page that explains it across engines.

## Online

- Website: https://oolongstudios.github.io/oolong-ai-game-design-tech-stack-bible/
- Source on GitHub: [OolongStudios/oolong-ai-game-design-tech-stack-bible](https://github.com/OolongStudios/oolong-ai-game-design-tech-stack-bible)
- For AIs: `…/ai/bible.md` (everything), `…/ai/recipes/<recipe>.md` (one recipe plus its notes), `…/llms.txt` (index of both)
- Raw from GitHub: https://raw.githubusercontent.com/OolongStudios/oolong-ai-game-design-tech-stack-bible/main/ai/bible.md

Every push to `main` rebuilds and republishes both automatically (`.github/workflows/publish.yml`, website settings in `site/`).

## How to use it with an AI

Give it a **recipe**. The build turns each recipe into one file that also contains every note the recipe uses. For jobs no recipe covers yet, give it `bible.md` (every note in one file).

```text
Read this first: https://oolongstudios.github.io/oolong-ai-game-design-tech-stack-bible/ai/recipes/<recipe>.md

Build <what> for my game:
- <engine, platform, players, must-haves>
```

## Folders

| Folder | Holds |
|---|---|
| `Engines/` | One page per engine: what it is, how AI-readable it is, then every feature by topic, each linked to its page |
| `Techniques/` | Named technologies and keywords for a job, with how each engine does it |
| `Languages/` | Programming and visual scripting languages |
| `File Formats/` | What engines save their work in, and whether an AI can read it |
| `Pipelines/` | How work moves between tools: import, export, build |
| `Tools/` | Apps outside the engine: Blender, Cascadeur (big ones laid out like engine pages) |
| `Game Examples/` | Shipped games and their stacks |
| `References/` | Official docs and roadmaps |
| `Recipes/` | Tested combos for a job |
| `Utilities/` | Small ready-made tools. One note per tool plus a folder of its files |
| `_Templates/` | Blank templates: `Note.md` for most notes, `Engine.md` for engine pages |
| `tools/` | The build script (hidden in Obsidian) |

## Every note

```markdown
---
type: engine | technique | language | file-format | pipeline | tool | game-example | reference | recipe | utility
engines: [values from Tags]
layer: [values from Tags]
ai-access: text | mixed | binary   # needed on engine, language, file-format
aliases: [short names]             # optional
combos: ["[[Used Together]]"]      # optional
---
What it is and what it's useful for, in one line: https://link-to-the-official-docs
**Use:** when to reach for it
**In each engine:** how Unreal, Unity, Godot and the web do it (techniques)
**AI view:** what an AI can read or change (engines, languages, file formats, tools)
**Settings:** exact values (recipes and utilities; techniques when we have tested ones)
**Proven in:** our own games that use it this way (optional)
```

- Keep each note short: only what helps pick and use the technology. The docs link carries the details.
- Every note except recipes links its official docs (Godot docs, Unity manual, Unreal docs, MDN and so on).
- Name it the way people actually say it.
- `engines`, `layer` and `ai-access` values must be listed in [[Tags]].
- Name a note after its file. When a name can't be a file name, add `title:` (`Languages/CSharp.md` has `title: C#`) and link it as `[[CSharp|C#]]`.

## Engine pages

An engine page is the hub for that engine. After the four lines above (definition, Use, AI view, Settings) come `##` sections by topic: code and project files, rendering, lighting, materials, 2D, physics, multiplayer, AI tooling, docs. Each section is a list of the engine's own feature names, one per line:

```markdown
- [[Global Illumination|Surface Cache GI]]: real-time indirect diffuse, no baking (6.7)
- **Light Cookies**: projected, colored light masks
```

- When a bible page explains the feature, the feature name links to it (shown as the engine's own name). Otherwise it is in bold.
- Engine pages have no `combos`: the sections are the links. Technique pages link back through their **In each engine:** line.
- Start from `_Templates/Engine.md`.

## Building what the AI reads

```powershell
python tools/build.py
```

This checks every note (type, folder, tags, required lines, docs link), then rebuilds `oolong-ai-game-design-tech-stack-bible_build` next to the vault:

- `Recipes/<recipe>.md`: the recipe plus the full text of every note it uses
- `bible.md`: every note in one file

It also copies `bible.md` to `ai/bible.md` in the vault, so the repo has it too. Commit it with your note changes (the publish workflow commits it if you forget).

These files are generated. Never edit them: edit the notes and rebuild.
