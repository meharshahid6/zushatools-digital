# 001 • Annual Budget Planner audit • 2026-12-15

**Release hold.** Evaluated product branch 36a20a38a37898fced80274ff464aba526616fd0. Existing files unchanged. Review the proposed flow before implementing fixes.

## Format decision

Prioritize Google Sheets with a clearly labelled import workbook, private Drive and ZIP + PDF. Test Excel as a distinct compatibility target later. The extension alone is insufficient. A dual-platform claim needs working native Excel tests including protections, blank dates and charts. No reliable platform-specific sales split was available.

| Comparable offer | Observed positioning | Implication |
|---|---|---|
| [LogicExcel](https://logicexcel.com/templates/budget-planner) | USD 19.99, 30 tabs, Excel and Sheets | Dual support is a viable future option. Keep our first journey short. |
| [Sorted Sheets](https://www.sortedsheets.uk/yearly-budget/) | GBP 6, one-sheet annual view in both | Annual summary and a clear start can be more important than more tabs. |
| [The Base Rate](https://thebaserate.money/budget-planner) | Free UK workbook with annual-cost support | Demonstrate a specific benefit such as how a payment changes cash and remaining bills. |

These are examples of advertised offers, not transaction volume or market-share estimates. [Google](https://support.google.com/docs/answer/1218656?hl=en) documents editor and owner limitations. [Microsoft](https://support.microsoft.com/en-us/excel/lock-cells-to-protect-them-in-excel) documents worksheet locking. Do not promise an owner-proof lock.

## Proposed first journey

Show the year first. Use the original light palette, descriptive labels and a single next action per step. Start month → starting balance → choose when you next expect income or skip → enter a monthly target → record a transaction → see the dashboard change. Never require a fabricated payday. If skipped, keep the annual view usable and leave the daily estimate unavailable. Show one worked example inline. Preserve historical reports via an editable reporting date. No added debt or investing modules.

## QA evidence and acceptance tests

### [QA-004 • Date entry and guided setup](https://github.com/meharshahid6/zushatools-digital/issues/4)

Owner feedback and source / metadata inspection. Date formats alone at Start Here B6/B8/B9, Plan C22:D221 and Transactions A6:A5005. Guide refers to date picker. Add date validation, visible date cues and locale-safe labels. Verify all six input types from a fresh import on desktop and mobile, including blank cells, invalid paste, leap day and US/UK dates. Record calendar interaction separately.

### [QA-005 • Formula overwrite silently raises spendable cash](https://github.com/meharshahid6/zushatools-digital/issues/5)

Reproduced on a synthetic Google copy. Replace Plan F22 with 1000. Bills drop from 900 to 0 and available cash jumps from 600 to 1500. Add supported protections, recovery guidance and integrity checks that suppress estimates on corruption. Test typing, paste and restore without blocking normal entry. Never promise a permanent lock to the copy owner.

### [QA-006 • Wildcard bill references break reconciliation](https://github.com/meharshahid6/zushatools-digital/issues/6)

Reproduced on a synthetic Google copy. Change Transactions G9 from RENT01 to RENT*. Status remains Posted, Plan F22 is 0 instead of 100 and dashboard shows 500 instead of 600. Use literal matching and enforce the documented ID format even after paste. Block invalid entries, detect ambiguous duplicates and verify the corrected baseline.

### [QA-007 • Scheduled debit incorrectly reported overdue](https://github.com/meharshahid6/zushatools-digital/issues/7)

Reproduced on a synthetic Google copy. Set reporting date 20 Jan 2027, due 25 Jan, planned debit 18 Jan. Plan H22 reports Overdue. Keep 900 reserved, show Check scheduled payment until due date passes. Verify partial payment, actual overdue, and paid states.

### [QA-008 • First-use comprehension and annual totals](https://github.com/meharshahid6/zushatools-digital/issues/8)

Owner could not identify payday, where to enter data or how results appear. Separate input and formula areas beyond color. Explain each with an example and show the next action. Label Plan F18 as annual budget remaining, clarify annual vs year-to-date. Check charts across a July–June year. Ask an independent novice to enter one expense, find the dashboard change and recover an error. Log time and missteps.

The coordinator restored the isolated copy to 2500 cash, 900 reserved bills, 600 left and 40 per day. Neither master was modified. No manual device interaction, user trial or Excel runtime test was performed during this review.

## Handoff by role

- UX reviewer owns QA-004 and QA-008 journey and light-theme preview. Get design review before implementation.
- Formula engineer owns QA-005 through QA-007, input validation and independent fixtures. No edits to buyer originals.
- QA reviewer checks the exact delivered ZIP on supported devices. Record build, task, platform, locale, observed result, evidence and blocker for every flow. Cover the first setup, each field, dropdowns, date pickers, transfers, repeated IDs, payments, schedules, new year, 5000 rows, formulas, dashboard, chart labels, recovery and guide. Do not treat source inspection as a manual pass.
- Coordinator reviews results, updates decisions and holds the listing until explicit owner permission. No auto-merge.
