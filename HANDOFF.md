# Product 002 • 18 Dec 2026
Private working prototype v0.1, gate 1 only. See products/002-small-business/{PRD,RESEARCH,QA}.md. Review demo first. Source build.mjs plus native.mjs. Do not release. Verify manual checks and collect owner feedback. Do not use actual financial data. 001 notes below are historical.

## 2026-12-15 • V2.3
Old private Google links updated in place after backup. Never use owner-entered data in mockups. Use the packaged Demo. Build in the product directory with python planner.py and python make_guide.py. Keep example_values.json beside the generator. Run python test_metadata.py. Deliver only Planner.xlsx, Demo.xlsx, Guide.pdf and Notices.txt. Older notes follow.

## 2026-12-15 • Owner review build
Blank and demo verified through Drive. See CURRENT-TASK.md. No browser login requested going forward. Historical entries follow.

# 2026-12-15 • Native bill regressions

Use product branch. See CURRENT-TASK.md. Private Google demo restored to synthetic baseline after testing. Seven warning ranges were applied only to the owner QA copy. No owner-proof lock. No release approval. Prior history follows.

# 2026-12-15 • V2 implementation in progress

Read CURRENT-TASK.md and [V2 test record](products/001-annual-budget/V2-QA.md). Retain the original buyer files. Do not package this build or use prior screenshots. The following entries are historical.

# 15 December 2026 • Version 2 audit

Use the product branch until merged. See [audit](products/001-annual-budget/AUDIT.md) for defects and assigned roles. Do not treat earlier "working" as release clearance. Google Sheets first. No Excel claim. No external demos or shop actions. The instructions below are history.

# 15 December 2026 • Annual Budget Planner

The owner approved full build for 001. The coordinator and specialist agents produced working files, checked Sheets import and prepared an offline draft. No public links or publication. Check CURRENT-TASK.md and CHECKPOINT.json. Independent UX and release acceptance pending. No secrets in Git.

# Verification handoff • 2026-12-14

Start at [START-HERE.md](START-HERE.md). [CURRENT-TASK.md](CURRENT-TASK.md) owns the next step. Owner accepted P00.1 infrastructure only on 2026-12-14. PR #1 merged into main at b37f4cdfe2972efba68c9531deae36d9e6d74ddf. Its tree matched the approved HEAD. No GitHub statuses or PR/push workflows were listed. All product gates remain pending.

## P01 research

Coordinator reviewed three independent assignments covering licensed reuse, buyer needs and QA. See CURRENT-TASK.md and LESSONS.md. Both code candidates remain unexecuted. Category evidence reviewed. Exact demand unresolved. No research delegated to the owner. No product or marketplace writes during P01. Base ee52ec14ac08bb1b0cf1d11af7e282a8aa3f124a.

## Codex evidence

- P00 at the base commit verified clean checkout, eight readable skills, local licenses and two simultaneous read-only workers. Recheck only affected paths when the baseline changes.
- P00.1 corrects P00's discovery conclusion. Isolated Codex CLI 0.172.0-alpha.2 app-server `skills/list` with forceReload found 8 enabled repo skills at the checkout root, zero from its parent. The separate cloud (47) and executor (0) catalogs listed no project skills. Neither catalog measures repo discovery. Model auto-selection and a live explicit skill turn were untested. The explicit `$reuse-first` repository fallback resolved the indexed name, matched frontmatter and loaded the reuse instructions.
- Official Codex [list schema](https://github.com/openai/codex/blob/main/codex-rs/app-server-protocol/schema/json/v2/SkillsListParams.json), [explicit input schema](https://github.com/openai/codex/blob/main/codex-rs/app-server-protocol/schema/json/v2/TurnStartParams.json) and [skill guidance](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/skill-creator/SKILL.md) were accessible. The developer site returned HTTP 403.
- Offline guard passed 3 tests. The command `python3 checks/draft_guard.py` covers draft eligibility only. Three JSON files, eight routes, local links and pending approval states passed validation. For routing, resolve each index value using [AGENTS.md](AGENTS.md), check the metadata name and compare the set to the eight skill directories.
- GitHub main ref read succeeded. Sheets ranges, Drive metadata and Etsy shop tools were listed only. No Codex Google access test or Etsy operation. Written Etsy authorization remains unverified.

## Reported by coordinating ChatGPT, not independently repeated here

- All eight adapted excerpts and both license texts matched the pinned upstream revisions cited by the skills. Both root NOTICE requests returned HTTP 404. This does not establish broader legal clearance or exclude other notices.
- Google Sheets creation and synthetic formula calculation succeeded (21 × 2 = 42). Etsy OAuth was previously reported connected. Neither report establishes this runtime's account access, scopes or authorization.
