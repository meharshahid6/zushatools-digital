# P01 research • 14 December 2026

## Decision

Conditional prototype only, pending owner approval. Earlier exploratory sample of 50 averaged about 248 lifetime views, below the owner's 500 target. Sampling and product age limit interpretation. Lifetime views cannot establish monthly searches or sales. No new automated Etsy analysis. No verified evidence yet for purchase intent at the proposed USD 12.99.

Coordinator decision • 14 December 2026. Test a narrow prototype at a proposed USD 12.99. Public search snapshots show comparable asking prices and buyer interest in the category, but do not establish exact search volume, conversion or willingness to pay. The earlier 9,655 matches were supply. Do not treat them as searches. No owner screenshots or manual keyword research required.

- [Annual paycheck comparison](https://www.etsy.com/market/yearly_budget_spreadsheet_template) showed USD 12.78 in an indexed snapshot. [Affordability planner](https://www.etsy.com/listing/4554550243/) offered a similar feature at USD 12.99. Differentiate through clarity and reliable updates.
- [Annual tracker buyer feedback](https://www.etsy.com/listing/1888608136/) suggests that guided examples reduce initial confusion. Prioritize one daily entry point, optional advanced controls and a short first-use video. Recheck with actual novice trials.
- After owner publication, compare search visits, orders, conversion, support problems and buyer feedback over like periods. If reach is weak review query fit and thumbnail, if qualified visits fail to convert review value proof and price. Change one variable at a time.

## Buyer problem

- [CFPB bill calendar](https://files.consumerfinance.gov/f/documents/cfpb_your-money-your-goals_bill_calendar_tool_2018-11_ADA.pdf) compares payments and income by week. Design implication: allow an optional planned debit date distinct from the due date. Reserve a payment due after payday if debited before it.
- [MoneyHelper irregular income](https://www.moneyhelper.org.uk/en/everyday-money/budgeting/how-to-budget-for-an-irregular-income) supports conservative budgeting. Keep expected income separate from posted cash. Defer optional scenarios until the basic journey is tested.

## Licensed options inspected via GitHub

1. [Dashboard builder](https://github.com/muhammad-s44/budget-planner/blob/69729ffce5863f8dd1b1313186eb0d786db26cc9/src/Code.gs) · [MIT](https://github.com/muhammad-s44/budget-planner/blob/69729ffce5863f8dd1b1313186eb0d786db26cc9/LICENSE), Haseeb Siddiqui 2026. First candidate for author-side buildDashboard helpers. Adapt selected formatting and construction logic to the original ledger and pay-window design. Avoid copying monthly sheets or requiring script access from buyers. Verify dependencies, triggers, external calls and generated formulas on a synthetic copy before adoption.
2. [Category matching](https://github.com/LT-codes/budget-planner/blob/61adef7cf5178ccd30c23d6f9368988920b9c066/Categorizer.gs) · [MIT](https://github.com/LT-codes/budget-planner/blob/61adef7cf5178ccd30c23d6f9368988920b9c066/LICENSE), L. T. 2026. Defer matchesTextRule_ and categorizeTitle_ until categorization is needed. Check dependencies and ambiguous merchant matches. Avoid full import and OCR flow for the first release.

Both licenses allow commercial modification subject to retaining copyright and permission notices in copies or substantial portions. Preserve full license and record changes at adoption. No code imported or run. Check third-party dependencies, assets and original seller contribution independently. Use native formulas for buyer calculations. Verify against PRD fixtures in Sheets. The offline draft guard cannot validate a workbook.
