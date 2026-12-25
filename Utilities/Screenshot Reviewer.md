---
type: utility
engines: [godot]
layer: [ai-tooling, rendering]
aliases: [shoot.py, godot-screenshot-reviewer]
combos: ["[[Godot Screenshots]]", "[[Independent Screenshot Review]]", "[[Godot Headless]]"]
---
Two parts: `shoot.py` takes pictures of any Godot 4 scene without a window popping up, and `godot-screenshot-reviewer.md` is an independent AI reviewer that judges them. Viewports: https://docs.godotengine.org/en/stable/tutorials/rendering/viewports.html
**Use:** after a visual change in a Godot project: take pictures, have them reviewed, fix, repeat
**Not for:** Unity, Unreal or web games (the reviewer works on any picture, `shoot.py` doesn't); mouse-driven moments: it can only press input actions
**Settings:** `python shoot.py <project> res://scene.tscn <output folder> --at 1,3,10 --size 1280x720 --do jump@1.5,move_right@2:0.8` · Godot's console program in `--godot` or the `GODOT` variable · keep `shoot.gd` next to `shoot.py` · it runs the scene as the real main scene · exit code 0 only if every picture was saved, isn't one flat color, and Godot printed no script or shader error · it adds an `override.cfg` to the project while it runs, removes it after, and refuses to start if there already is one · it plays with the project's normal save files

**Reviewer in Claude Code:** copy `godot-screenshot-reviewer.md` into the project's `.claude/agents/` (or `~/.claude/agents/` for every project) and ask:

```text
Use the godot-screenshot-reviewer agent on <picture paths>.
Genre: <genre>. The player should be <doing what>.
```

**In another AI:** start a new chat, paste the file's text below its `---` block, and attach the pictures.
**Get it:** https://raw.githubusercontent.com/OolongStudios/oolong-ai-game-design-tech-stack-bible/main/Utilities/Screenshot%20Reviewer/shoot.py · `shoot.gd` and `godot-screenshot-reviewer.md` in the same folder
