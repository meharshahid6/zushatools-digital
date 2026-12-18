# Cross-product quality memory

Updated 2026-12-18. This is the infrastructure handoff. The 001 candidate lives on [PR 3](https://github.com/meharshahid6/zushatools-digital/pull/3). Main and product branches may have different approval histories. Read the current branch instructions and dated decisions. Do not transfer approvals between branches or infer them from a published item.

Run from the repository root with Python 3.11 or newer. No setup or keys.

```sh
python3 checks/draft_guard.py
python3 -m unittest discover -s checks -v
python3 checks/quality.py
python3 checks/quality.py --strict --product 001 --archive /path/to/buyer.zip
```

Pull requests and pushes to main replay past mistakes and print outstanding holds in the job summary. Reporting can succeed with known holds. Strict or archive mode exits 1 for any outstanding item. Invalid evidence fails the check. Neither mode publishes or grants permission. No scraping, autonomous rewrites, paid AI services or scheduled runs.

## Improve after each issue

1. Search regressions.json and the product audit by cause. Use the issue template for new failures. Record a synthetic reproduction. Never copy buyer data or private URLs.
2. Reuse a matching rule. For a new cause, add a unique ID, code, minimal failing override of the synthetic baseline and a corrective instruction to regressions.json. The test suite discovers each case without a new test runner. Confirm it fails before changing holds(). Test product calculations in the product suite as well. For visual issues record a device checklist and leave a manual hold until independently verified.
3. Fix in a scoped PR. Record before/after, revision and reviewer. Keep the negative example when a finding is resolved. Do not silence the check by deleting cases. Update the observed fields only from evidence and reconcile expected_holds against the report in the same review. Use Git history for prior states.
4. For new products register an ID in PRODUCT-REGISTRY.json. Missing snapshots report HOLD. Copy the 001 structure, replacing every field. Set tabs and notice to empty lists only when irrelevant. Set preview_verified only after visually reviewing the screenshots. Source is the tested commit. Set recheck_on to the next planned evidence review. A future reviewed date fails validation. At or beyond recheck_on the next run adds a hold independently of expected_holds. The first review interval is one week for this new listing. Candidate identifies the tested build. Hash the exact ZIP with sha256sum. Archive checks compare that pinned artifact, entries and required notice text. Rebuilt ZIP bytes can differ even with the same content. Review again after any file or copy change.
5. Before any handoff, rerun strict mode against the actual buyer ZIP, compare linked files separately and confirm owner gates. Recheck current evidence, especially discounts, AI wording, image controls and access from an unrelated account. No live data is fetched and no screenshot, AI use or link permission is inferred by the checker.

## Evidence for 001

Owner-supplied workbooks matched V2.2 on 2026-12-18. The live price snapshot was USD 9.00. The same amount is used as the undiscounted effective price for this check. Owner floor is USD 10.00. The second mockup showed three unsupported tabs. The AI note covered only images. The PDF linked two XLSX files with buyer access unconfirmed. The supplied notice lacked the prior MIT text. These are follow-up findings, not a claim that Etsy's ZIP was downloaded or a legal assessment. The candidate hash is for the retained V2.3 ZIP. The custom category rule in the product tests must continue reconciling arbitrary expense labels to Other. Review the product branch QA log separately.

## Reuse

Extends the repository's own checks/draft_guard.py at ee52ec14ac08bb1b0cf1d11af7e282a8aa3f124a and existing regression process. Uses Python standard library unittest, hashlib and zipfile instead of adding a test framework or a hosted AI service. The workflow references [actions/checkout](https://github.com/actions/checkout/tree/d23441a48e516b6c34aea4fa41551a30e30af803) by immutable SHA, MIT, Node 24, unmodified, no code vendored or distributed to buyers. Use only included GitHub Actions capacity.
