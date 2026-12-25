---
type: technique
engines: [godot]
layer: [build, ai-tooling]
aliases: [Headless, --headless, Headless Tests]
combos: ["[[Godot Screenshots]]", "[[Performance Budget]]", "[[GDScript]]"]
---
Running Godot with no window, no drawing and no sound, so an AI or a build script can check a game without disturbing anyone: https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html
**Use:** does it load, do the rules work, do two copies stay in sync, imports, bakes, exports, dedicated servers
**Not for:** anything about looks. Headless uses a dummy renderer: no pictures, **shaders are never compiled**, GPU data reads back empty, and frame times leave out drawing → [[Godot Screenshots]]

| Job | Command |
|---|---|
| Import new files and class names | `godot --headless --path . --import` |
| Does a script parse? | `godot --headless --path . --check-only --script res://x.gd` |
| Does a scene run? | `godot --headless --path . res://x.tscn --quit-after 300` |
| Run a test | `godot --headless --path . --fixed-fps 60 --script tests/x.gd -- --my-option` |
| Export | `godot --headless --path . --export-release "Windows Desktop" game.exe` |

**Settings:** use the `_console` program on Windows, or you see no output · `--fixed-fps 60` stops waiting for real time, so a minute of play takes seconds and gives the same steps each run · your own options go after `--` and are read with `OS.get_cmdline_user_args()`

- **Test script:** `extends SceneTree`, start with `run.call_deferred()` in `_initialize()`, wait with `await physics_frame`, end with `quit(1)` on failure. Don't `await` in `_init()`: it hangs.
- **Autoloads:** a `--script` file is read before they exist, so `load()` game scenes inside the deferred function; don't `preload` scripts that use them. If that still fails, run a small test scene instead.
- **Drive it like a player:** send `InputEventKey` through `Input.parse_input_event()`.
- **Read the output too.** Godot can print `SCRIPT ERROR` and still exit with code 0. Always run with a time limit.
- **Test saves apart from real ones**, or a test wipes your progress.
- **Multiplayer on one PC:** start several headless copies, one host and the rest joining.
- Report what headless couldn't check. "Loads with no errors" is not "looks right".
**Proven in:** ArcadeTogether, SidewalkSweeper, ArmyDragonCommander
