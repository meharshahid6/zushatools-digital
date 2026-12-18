# ZushaTools Digital operating agreement

Read START-HERE.md first and the relevant PRD only for product work. Follow BRAND_GUIDE.md v1.2 for visuals. These owner decisions override older proposals. The current Etsy title stays "Smart Digital Tools for Work & Everyday Life". Use Roman Urdu with the owner and plain English with USA and UK buyers.

## Working method

- For this project, “research” means live Etsy marketplace research through Etsy MCP Pro using the official Etsy API unless the owner specifies another scope. Apply the research protocol in POLICY.md before delegating or calling tools. Never substitute web results, Google Trends or a saved keyword sheet for a live Etsy check.

- One coordinator assigns focused research, UX, engineering, independent QA and listing tasks where available. Keep a single source of truth per product in products/<id>/. No simultaneous edits to the same file. Record what ran and what was only planned.
- Use existing subscriptions and free cloud resources only. Avoid paid trials, metered overages and required local installs. Prefer small diffs, cached non-sensitive findings, targeted tests and reusable modules. Never share credentials across AI accounts.
- Before coding, compare maintained open-source solutions and native features. Record URL, pinned version or commit, license, commercial and redistribution rights, notices, dependencies and modifications. Reject unclear rights. Preserve license texts when required. Check the original seller design separately.
- Owner gates in order: (1) research and PRD before build, (2) working prototype and UX before final packaging, (3) tested delivery and listing for manual release. Record explicit approval with date and scope. Do not infer approval from elapsed time.
- Use separate dedicated Google account for Sheets and Drive. Test a buyer copy without master edit access, data leakage or customer tracking. Never commit tokens, private links or actual financial data.
- Follow POLICY.md before research or external writes. Only prepare drafts. Owner alone publishes. Keep asking price and discounted price at least USD 10. No review incentives or discounts linked to ratings.
- At handoff replace stale evidence in HANDOFF.md and update CURRENT-TASK.md with the next action. Keep START-HERE.md stable. New accounts need their own private repository access and provider authentication. Do not assume previous chat memory, active integrations or background agents.

## Mandatory reuse and portable workflows

Before implementing any source file, use reuse-first. If a suitable licensed, commercially compatible solution exists, adapt it instead of rebuilding. Retain required notices. Do not vendor whole repositories unnecessarily. If no eligible option exists, document the search and discuss the uncovered gap before bespoke implementation. Never resell lightly edited templates.

Select only the relevant SKILL.md using the routing rule below. On hosts without automatic discovery open the path directly. Never install upstream executables automatically. Use narrow file reads, small patches and summary handoffs. Avoid repeated scans and duplicate agent work.

Check maintained alternatives and dependencies against the exact revision. Record comparisons, rejection reasons, rights and modifications alongside the PRD before coding. Preserve required attribution.

## Routing and context

Use [SKILL-INDEX.json](SKILL-INDEX.json) to map the current task to a skill. For a named request match the exact value. Open the repository root for Codex discovery. Use an explicit skill mention such as `$reuse-first` where supported, or read `.agents/skills/<value>/SKILL.md` directly. Verify the frontmatter name. Load only the current step. No match means use the standing rules alone. Stop if a required skill is missing. Routing never grants approval.

Start with a path-limited Git diff against the last verified revision. Reuse unchanged evidence only for the same scope and environment. Recheck volatile access separately. Work solo for simple tasks. For authorized parallel work send only goal, allowed paths, constraints and acceptance test. Return changes, evidence and risks.

## Approval record

[CHECKPOINT.json](CHECKPOINT.json) tracks the active product and approvals. Null, missing, stale, conflicting or out-of-scope entries block the affected step. Require explicit owner approval with date, scope and matching [DECISIONS.md](DECISIONS.md) entry for every applicable gate in order. Infrastructure acceptance is separate. On product change preserve prior evidence and reset product gates. Owner alone publishes.

## Learn during each authorized task

Read relevant entries in [LESSONS.md](LESSONS.md) before changing a component. The coordinator owns shared edits. Give workers independent paths and acceptance criteria. QA should derive expected results independently. Review evidence before integrating.

When a failure appears, deduplicate by symptom and cause, reproduce with synthetic inputs, and record the expected and observed values. Distinguish hypotheses from verified defects. Within approved scope, extend an existing test to fail before the fix, apply the smallest compatible patch, rerun affected tests plus python3 checks/draft_guard.py and record evidence. For manual-only cases keep a reproducible checklist. Promote recurring fixes to the relevant shared skill only after review. Avoid private data. Do not weaken gates, overwrite owner decisions, merge automatically or schedule paid jobs.

Report to owner in Roman Urdu with completed work, evidence, blockers and one next decision. Update GitHub handoff so the owner does not need to relay agent outputs.

## Mandatory buyer-path audit for spreadsheet releases

For each advertised platform test a fresh import from the actual delivered ZIP. Record application/version, locale, device, input, expected, observed, evidence, reviewer and build. Tag each result as manual UI, automated calculation, source review or not tested. A successful API calculation does not prove a calendar opens, a dialog warns or the flow works on mobile. Assignment to QA alone is not a pass. Use synthetic copies only. Test formula overwrite and bulk paste, recovery, dates, ID matching, partial bills, day boundaries and totals. Require plain-language first-use instructions and independent verification after each fix. See LESSONS.md. No Etsy draft creation or edits without separate fresh owner approval.
