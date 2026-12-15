# Regression register

Use one ID per cause. Record scope, input, observed and expected behavior, cause, test path or checklist, fix revision, verifier and remaining risk. Track proposed → reproduced → fixed → independently verified. Never infer a fix from a passing unrelated test.

## Infrastructure

- INF-01 • Diagnosed in P00.1. Parent registry count was misread as a discovery failure. Open the repository root and compare enabled repository skills with the index. Prior observation 8/8. Explicit model invocation is separate. See HANDOFF.md.
- QA-001 • Guard boundary, verified by source review. checks/draft_guard.py validates a synthetic manifest only. Its true result does not grant write access. Before any future write integration require a separate negative test with absent, stale or mismatched product approvals and assert zero outbound calls. Also verify the target shop, policy and current authorization. No live action.

## Planner 001 • Regression cases

- QA-002 • Today is payday. With 300 cash, 400 due today and an unposted deposit, warn about a potential 100 gap. Never divide by zero. See product acceptance criteria.
- QA-003 • Repeated payment can hide behind unchanged remaining cash. Assert ledger cash and outstanding bills separately. See product acceptance criteria.

## Buyer journey and reconciliation • 2026-12-15

- [QA-004](https://github.com/meharshahid6/zushatools-digital/issues/4) • Date entry and guided setup • Open UX finding
- [QA-005](https://github.com/meharshahid6/zushatools-digital/issues/5) • Formula overwrite silently raises spendable cash • Reproduced on isolated Sheets copy
- [QA-006](https://github.com/meharshahid6/zushatools-digital/issues/6) • Wildcard bill references break reconciliation • Reproduced on isolated Sheets copy
- [QA-007](https://github.com/meharshahid6/zushatools-digital/issues/7) • Scheduled debit incorrectly reported overdue • Reproduced on isolated Sheets copy
- [QA-008](https://github.com/meharshahid6/zushatools-digital/issues/8) • First-use comprehension and annual totals • Open UX finding

[Reproduction steps and acceptance criteria](products/001-annual-budget/AUDIT.md). Test each independently before release. Do not close based on documentation edits.
