---
name: parallel-work
description: Coordinate independent approved tasks when delegation is authorized.
---

# parallel-work

Use one coordinator. Split only independent work with distinct write paths. Give each worker a goal, allowed paths, constraints and acceptance test. Keep shared files with the coordinator. Return a compact diff summary, checks and risks. If delegation is unavailable run sequentially and disclose it.

## Verification

After agents return:
1. **Review each summary** - Understand what changed
2. **Check for conflicts** - Did agents edit same code?
3. **Run full suite** - Verify all fixes work together
4. **Spot check** - Agents can make systematic errors

Modified for ZushaTools Digital. Abridged from https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/dispatching-parallel-agents/SKILL.md with project-specific steps. See licenses/superpowers.txt at repository root.
