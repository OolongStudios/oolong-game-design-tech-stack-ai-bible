---
type: recipe
engines: [godot]
layer: [build, rendering, ai-tooling]
aliases: [Godot Self-Check, AI Test Loop]
---
How an AI checks its own Godot work, cheapest check first, before handing it to a person.
**Use:** [[Godot Headless]] · [[Godot Screenshots]] · [[Independent Screenshot Review]] · [[Screenshot Reviewer]] · [[Performance Budget]] · [[GPU vs CPU Work]]
**Settings:** 1. headless: it loads and its test passes, with no `SCRIPT ERROR` in the output · 2. changed how it looks → pictures, which also compile the shaders · 3. an independent reviewer on those pictures · 4. draws a lot or runs many copies → benchmark on a real graphics card · 5. tell the user what was checked, what wasn't, and what to try by hand · a small code change needs only step 1
