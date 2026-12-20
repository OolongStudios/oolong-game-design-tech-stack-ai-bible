---
type: technique
engines: [unity]
layer: [ai-tooling, editor]
aliases: [Unity AI MCP]
combos: ["[[Unity]]", "[[Unity YAML Scenes]]"]
---
Unity's MCP (Model Context Protocol) server in the AI Assistant package (com.unity.ai.assistant, prerelease in 2026): lets an outside AI agent work in the Unity Editor.
**Use:** letting an AI manage scenes, assets and scripts and read the console without editing [[Unity YAML Scenes]] by hand
**Not for:** projects that must stay offline or locked down; the connection needs approval in Project Settings
**In each engine:** Unity: built-in MCP in the AI Assistant package · Unreal: MCP planned for Unreal Engine 6 · Godot: community MCP servers, though its text files are already easy to edit directly
**AI view:** turns Unity's hardest parts for an AI (scene wiring, references) into tool calls
