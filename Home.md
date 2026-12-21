# AI Game Design Tech Stack Bible

A vocabulary of game tech stacks for AIs that build games: engines, languages, named technologies (Nanite, Lumen, client-side prediction, prefabs), file formats and pipelines. The AI already knows most of these terms. Each note pins down what the term is, which engines use it and how, and how readable it is for an AI, so the AI picks the right technology for the job and doesn't improvise.

Sibling of the [Oolong AI Level Design Bible](https://github.com/OolongStudios/oolong-ai-level-design-bible), built the same way.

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
| `Keywords/` | Keyword sheets: every named feature and setting of one engine or tool, each with a few words on what it is |
| `Engines/` | Engines and ways of making games, with how AI-readable each one is |
| `Techniques/` | Named technologies and keywords for a job, with how each engine does it |
| `Languages/` | Programming and visual scripting languages |
| `File Formats/` | What engines save their work in, and whether an AI can read it |
| `Pipelines/` | How work moves between tools: import, export, build |
| `Tools/` | Apps outside the engine: Blender, Cascadeur |
| `Game Examples/` | Shipped games and their stacks |
| `References/` | Official docs and roadmaps |
| `Recipes/` | Tested combos for a job |
| `Utilities/` | Small ready-made tools. One note per tool plus a folder of its files |
| `_Templates/` | The blank note template |
| `tools/` | The build script (hidden in Obsidian) |

## Every note

```markdown
---
type: keywords | engine | technique | language | file-format | pipeline | tool | game-example | reference | recipe | utility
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
**Settings:** exact values (recipes and utilities)
```

- Keep each note short: only what helps pick and use the technology. The docs link carries the details.
- Every note except recipes links its official docs (Godot docs, Unity manual, Unreal docs, MDN and so on).
- Name it the way people actually say it.
- `engines`, `layer` and `ai-access` values must be listed in [[Tags]].

## Building what the AI reads

```powershell
python tools/build.py
```

This checks every note (type, folder, tags, required lines, docs link), then rebuilds `oolong-ai-game-design-tech-stack-bible_build` next to the vault:

- `Recipes/<recipe>.md`: the recipe plus the full text of every note it uses
- `bible.md`: every note in one file

It also copies `bible.md` to `ai/bible.md` in the vault, so the repo has it too. Commit it with your note changes (the publish workflow commits it if you forget).

These files are generated. Never edit them: edit the notes and rebuild.
