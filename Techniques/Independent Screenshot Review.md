---
type: technique
engines: [any]
layer: [ai-tooling, art]
aliases: [Screenshot Review, Independent Reviewer, Fresh Eyes Review]
combos: ["[[Screenshot Reviewer]]", "[[Godot Screenshots]]"]
---
A second AI that never saw the code judges the pictures, because the one that made a change sees what it meant to make: https://code.claude.com/docs/en/sub-agents
**Use:** before calling a visual change done; choosing between two versions; reviewing a whole set of art
**Not for:** motion, timing, sound or fun: a still can't show them, so a person has to play it
**Settings:** a fresh agent with no memory of the work · it gets only the pictures, one line on the genre and what the player should be doing, and a style reference if there is one · it doesn't get the code, what changed, or your opinion · it can read pictures but can't edit anything

1. Take the pictures with [[Godot Screenshots]] at the size a player sees.
2. The reviewer says what it sees first, and only then scores Read, Fit and Quality from 0 to 10.
3. Fix its top problem, take the same pictures again and use a **new** reviewer. The old one remembers.
4. Stop at SHIP, or after 3 rounds: then show the user the pictures and what is left.

- For before and after, name the files A and B, not old and new.
- The user's own taste and art direction beat the reviewer's.
- Check its claims against the picture. It can be wrong too.
