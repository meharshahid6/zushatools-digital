---
name: release-check
description: Verify release evidence, Etsy content and draft safety before handoff.
---

# release-check

Read POLICY.md. Check seller originality, licenses, AI disclosure, 13 relevant tags, truthful previews, working delivery links and price including discounts. Run python3 checks/draft_guard.py from root. Its unit tests do not certify a listing. No automated Etsy analytics. Keep offline unless permissions are proven. Never publish.

Follow quality/README.md. Run python3 checks/quality.py --product PRODUCT_ID --archive PATH_TO_ZIP --strict with the actual product and archive. Report any hold and check the separate PDF, buyer links and manual evidence before recommending release.

## The Gate Function

```
BEFORE claiming any status or expressing satisfaction:

1. IDENTIFY: What command proves this claim?
2. RUN: Execute the FULL command (fresh, complete)
3. READ: Full output, check exit code, count failures
4. VERIFY: Does output confirm the claim?
   - If NO: State actual status with evidence
   - If YES: State claim WITH evidence
5. ONLY THEN: Make the claim

Skip any step = lying, not verifying
```

Modified for ZushaTools Digital. Abridged from https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md with project-specific steps. See licenses/superpowers.txt at repository root.
