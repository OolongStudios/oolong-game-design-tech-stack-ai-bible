---
type: technique
engines: [godot]
layer: [rendering, scripting]
aliases: [GPU vs CPU, CPU Bound, GPU Bound, Bottleneck]
combos: ["[[Fast 2D Drawing]]", "[[GPU Instancing and Batching]]", "[[Performance Budget]]"]
---
Deciding which processor does a job, and finding out which one is slowing the game down: https://docs.godotengine.org/en/stable/tutorials/performance/general_optimization.html
**Use:** before optimizing anything, and when planning something with hundreds of moving parts
**Not for:** guessing; measure first with [[Performance Budget]]
**Settings:** find the slow side: compare the same scene in a window and with `--headless` (no drawing). Much faster headless = drawing is the problem, about the same = scripts or physics are · drawing has two costs: CPU time spent preparing it (many draw calls, new buffers) and GPU time spent on pixels (big screens, heavy shaders). Read them apart with `viewport_get_measured_render_time_cpu` and `_gpu`

| Give it to | Work like |
|---|---|
| CPU, main thread | rules, input, scores, anything a save or the network needs |
| CPU, worker thread | big simulations as flat packed arrays, stepped at a fixed rate; read the results only after the join |
| GPU, shaders | looks only: movement between ticks, animation, flashes, health bars, particles |
| GPU, MultiMesh | many copies of one model |
| GPU, compute shader | big grids where every cell follows the same rule, such as snow, dirt or fluid |

- Don't read GPU results back every frame: the CPU has to wait for them. Keep the version the rules need on the CPU.
- A crowd needs no node or physics body per unit: simulate arrays at 30 ticks a second and let the shader blend between ticks.
**Proven in:** ArmyDragonCommander (hundreds of soldiers: a worker-thread simulation, one MultiMesh per class, animation in the shader), SidewalkSweeper (ground cover as a compute shader)
