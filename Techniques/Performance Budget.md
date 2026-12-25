---
type: technique
engines: [godot]
layer: [rendering, build]
aliases: [Speed Cap, Benchmark, Frame Budget]
combos: ["[[GPU vs CPU Work]]", "[[Fast 2D Drawing]]", "[[Godot Headless]]"]
---
A fixed limit on what one piece of the game may cost, checked by a benchmark that fails when it is passed: https://docs.godotengine.org/en/stable/classes/class_performance.html
**Use:** games made of many similar parts (cabinets, enemies, levels), so one bad part can't hide in the average
**Not for:** running with `--headless` or a software renderer: the numbers wouldn't be real, so the benchmark should refuse
**Settings:** caps for one machine on an RTX 5070-class card at 1920×1080: 3 ms frame time · 2 ms GPU time · 400 draw calls · 10 ms slowest game tick · 100 KB/s network for the whole session. Set your own for your target PC

- Measure an empty room first and take it off, so only the thing itself counts.
- Vsync off, no frame cap, fixed window size, bots playing, 2 s warm-up (shaders compile on first sight), then 5 s of samples.
- Time by the wall clock; a game timer runs slow when frames do.
- Record the average, the 99th percentile and the worst frame. An average hides hitches.
- Add one row per run to a CSV with the commit and the graphics card, and compare only rows from the same card.
- Exit code 1 when anything is over its cap.
**Proven in:** ArcadeTogether
