---
name: reuse-first
description: Before any source change, compare existing components and licensed upstream solutions.
---

# reuse-first

Search the repo and prior decisions first. For missing functionality inspect the upstream source, exact revision, license, assets and dependencies. Record fit, legal conditions, modifications, attribution, test command and rejection reasons beside the product PRD. Reuse the smallest suitable module and patch only gaps. If blocked by network, mark research incomplete. Never assume no alternative exists.

## Scope Check

If the spec covers multiple independent subsystems, it should have been broken into sub-project specs during brainstorming. If it wasn't, suggest breaking this into separate plans — one per subsystem. Each plan should produce working, testable software on its own.

Modified for ZushaTools Digital. Abridged from https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md with project-specific steps. See licenses/superpowers.txt at repository root.
