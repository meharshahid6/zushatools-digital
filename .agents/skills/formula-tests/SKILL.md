---
name: formula-tests
description: Extend existing tests for spreadsheet calculations or regressions.
---

# formula-tests

Reuse the current test harness. Start with a failing case and independent expected value. Apply minimal changes, rerun and refactor. For planner 001 verify 600 remaining and 40 daily from the PRD. A partial bill payment must reduce cash and outstanding bills equally. Check missing dates, duplicates, leap years, transfers, insufficient funds and both locales.

## Good Tests

| Quality | Good | Bad |
|---------|------|-----|
| **Minimal** | One thing. "and" in name? Split it. | `test('validates email and domain and whitespace')` |
| **Clear** | Name describes behavior | `test('test1')` |
| **Shows intent** | Demonstrates desired API | Obscures what code should do |

Modified for ZushaTools Digital. Abridged from https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md with project-specific steps. See licenses/superpowers.txt at repository root.
