---
type: technique
engines: [godot]
layer: [rendering, ai-tooling]
aliases: [Screenshots, Off-Screen Screenshots, Hidden Window Capture]
combos: ["[[Godot Headless]]", "[[Independent Screenshot Review]]", "[[Screenshot Reviewer]]"]
---
Saving pictures of a running game from a script, so an AI can see its own work, without a window jumping up on the user's screen: https://docs.godotengine.org/en/stable/tutorials/rendering/viewports.html
**Use:** after any visual change; before and after pictures; shader checks, since a real render is the only thing that compiles them
**Not for:** `--headless`, which draws nothing. A picture needs a real window and a graphics card, but the window can be hidden
**Settings:** the ready-made way is the [[Screenshot Reviewer]] tool's `shoot.py`

| Way | How | Good for |
|---|---|---|
| Off-screen window | the scene runs as normal in a borderless window at -9000, -9000; save `root.get_texture()` | the default: the whole game with menus and HUD |
| Hidden window | `root.visible = false`, and the scene inside a SubViewport with `UPDATE_ALWAYS` | any picture size, several cameras. Not for scenes that check `current_scene`: they may not start, and the picture is blank |
| One screen in the world | the same call on that SubViewport | an arcade cabinet's or console's picture |
| Photo stage | a small scene with fixed cameras, light and background | characters, props and poses, always from the same angles |
| Blender in the background | export the pose or level headless, render it in Blender | when no window may open at all; it isn't the game's own look |

```gdscript
await RenderingServer.frame_post_draw
await RenderingServer.frame_post_draw   # the first frame can still show the old picture
view.get_texture().get_image().save_png(path)   # view = root, or your SubViewport
```

- **Stop the fullscreen flash:** the project's fullscreen setting beats `--windowed`. Override the window settings for that run: windowed, borderless, `no_focus`, far off-screen. Use a temporary `override.cfg` or a small stand-in project that links to the real folders.
- **Same picture every time:** seed the random numbers, use `--fixed-fps 60` and count ticks, not seconds.
- **Set up the moment** instead of playing to it: put the player there, start the fight, then take the picture.
- **Pick telling moments:** title, first seconds, busiest fight, menu, game over, and the worst camera angles. A quick set is 3, 10 and 30 seconds in.
- **Look at the picture before trusting it.** A blank one saves without any error; fail the run if it is one flat color.
- Wait for things to settle: a few frames for UI, longer for temporal anti-aliasing and particles.
**Proven in:** ArcadeTogether, SidewalkSweeper, QwenForge
