# 001 • Annual Budget Planner Spreadsheet
Checkpoint 1 proposal • 14 December 2026 • Awaiting owner decision

See [P01 evidence and licensed options](RESEARCH.md). Proposed scope only.

## Research decision

Conditional pilot. Past exploratory results did not meet the owner's 500 average lifetime views target. Results were skewed toward established items and are not a sales forecast. Demand for the exact phrase is unverified. The coordinator recommends a limited prototype. No owner research task. Keep the exact search volume unknown until authorized evidence exists.

## Original seller brief

Help a beginner answer “What can I spend before payday, and how will that affect my year?” US and UK English. First release in Google Sheets, undated, reusable for future years. Proposed test price USD 12.99 with USD 10 minimum including offers. No Excel or bank sync claim.

## Buyer journey

1. Open the Start Here PDF, choose an empty copy or labelled demo and follow the short captioned video. Explain Google account, supported devices and privacy.
2. Set country, start month, available opening cash and next payday. Add bills and an optional reserve. Show a usable estimate within five minutes as a usability target.
3. Use one transactions table with date, account, type, category, amount and optional transfer destination. Add a bill reference to mark paid amounts. Use positive amounts with explicit type. Show mistakes inline.
4. Show remaining cash, total commitments, spending estimate and next due date first. Include an expandable calculation breakdown and a shortfall message. Two charts cover monthly budget vs actual and annual cash trend. Use original Modular Z and light theme from the guide.
5. Optional advanced area for weekly, biweekly, twice-monthly or monthly pay, extra paychecks, sinking funds and multi-account transfers. Provide worked examples. Defer debt amortisation, bank integrations and multi-currency conversion.

## Calculation contract

Closing cash equals opening cash plus posted income less posted spending. Matched transfers between included accounts net to zero. For the current pay window subtract unpaid bills with a planned debit or due date before payday (use the earlier date) including overdue bills, remaining essentials, reserved savings and buffer from current available cash. Never reserve a paid amount twice. Exclude future income. Show a negative result as a shortfall. Missing or past payday requires input, with no daily allowance until corrected. Same-day obligations appear separately with a warning about deposit timing. Use one currency per copy. Annual totals include exactly twelve months from the selected start.

## Acceptance before delivery

- 2500 cash less 900 bills, 500 essentials, 300 savings and 200 buffer gives 600 or 40 daily over 15 days. Paying a matched 100 bill reduces both cash and outstanding bills by 100 and leaves 600.
- Check partial payments, transfer neutrality, duplicate warnings, insufficient cash, blank data, zero, invalid dates, leap day, year rollover, end-of-month recurrence and three-paycheck months. Reconcile chart totals independently.
- Test actual buyer copies in Google Sheets for US and UK dates, currency, mobile input, protected formulas, access, 5000 transactions and a new year without losing prior data. Time a novice setup. Identify untested scenarios explicitly.
- Deliver editable master, clean and demo versions, PDF, video, troubleshooting and tested copy links. No personal data. Prepare English listing with actual screenshots, 13 relevant tags, accurate limitations, AI disclosure where applicable and original design evidence. Follow POLICY.md.

## Additional acceptance cases from QA review

- QA-002. If payday equals today and income has not posted, leave daily allowance blank. Show same-day commitments and the potential gap of 100 for 300 cash against 400 due today. No projected salary in cash.
- QA-003. Repeat the same 100 payment with identical transaction ID. Count it once, flag the duplicate, and verify cash 2400, bills 800 and remaining 600. Equal amounts with distinct IDs are not automatically rejected.
- For a bill due Friday but scheduled to debit Tuesday before Wednesday payday, reserve once in the current period. With no scheduled date, use the due date.

## First-use test for checkpoint 2

Show only Start Here, Dashboard, Transactions and Plan in default navigation. Make advanced options optional. A first-time user should be able to set a payday, enter one bill, explain the available amount and record a partial payment without help in five minutes. Show each deduction and unresolved inputs. Never advertise a setup time until observed. Test blank and demo copies separately. Include a captioned walkthrough and a one-page guide for release.

## Owner gates

1. Research and scope pending. 2. Working prototype and usability pending. 3. Complete tested delivery and draft pending. No buyer product has been built.

## Working release notes • 2026-12-15
The initial proposal above is historical. See QA.md for as-built scope and limits. User requested the full working tool and ZIP/PDF delivery. The four visible tabs are Start Here, Dashboard, Transactions and Plan. Bills through payday are included conservatively. A same-day payday shows Due today. The owner has not yet reviewed the working edition.
