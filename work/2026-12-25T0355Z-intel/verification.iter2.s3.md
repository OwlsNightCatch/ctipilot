**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-25T04:53:33Z · ended_at=2026-12-25T04:56:22Z · duration_seconds=169

## Verification report: 2026-12-25T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- #1 Oberentfelden summary password advice: confirmed fixed, matches the notice (portal password as a precaution, plus where reused).
- #2 Oberentfelden takeaway wording: confirmed fixed.
- #6 Oberentfelden speculative sentence: confirmed removed.
- #7 Oberentfelden 'will write' by post: confirmed fixed.
- #24 Movable Type first sentence: confirmed fixed (three flaws, two added by CISA).
- #25 Movable Type Listing Framework citation: confirmed fixed, mt-933 carries the admin panel and Data API wording.
- #26 PaperCut Detection split by data source: confirmed fixed against the notice's list.
- #29 PaperCut affected versions and version 24 path: confirmed fixed, CERT-FR list and PaperCut FAQ carry both.
- #30 Movable Type 'until you can' restored: confirmed fixed.
- #31 Movable Type sentence split: confirmed fixed.
- #32 PaperCut 'under targeted exploitation': confirmed fixed.

### F3 Citation does not support the claim

#1 · 2026-12-25/oberentfelden-utility-customer-data-copied-at-software · claim 3ff47d4e36 · "copied customer data, mainly customer and address data."
  The summary drops the notice's hedge. The page says "Nach aktuellem Kenntnisstand handelt es sich insbesondere um Kunden- und Adressdaten" (as far as currently known); the body keeps it ("as far as known"), the summary states the data types as settled. Write "mainly customer and address data as far as known". Page: https://www.oberentfelden.ch/_rte/information/3100051
  class: modality

#2 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim d86f91e708 · "and, since 24 December, CVE-2026-139968, through which an unauthenticated attacker may execute Perl code."
  (low confidence) "Since 24 December" reads as if attacks on CVE-2026-139968 began that day. The source dates only its note: "《2026年12月24日 15:00 追記》 CVE-2026-139968 についても攻撃を観測しています" (note added 24 December: attacks on it are being observed too). The body ("observed by 24 December") and the record summary ("were reported on 24 December") bound it correctly. Write "and, as Six Apart added on 24 December, CVE-2026-139968". Page: https://www.sixapart.jp/movabletype/news/2026/12/22-1100.html
  class: date

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 1)

Coverage: no missed angle found on this shard's entries (the whole-run checks belong to shard s1)
Claims: 39 in scope, 39 with a verdict row (F3 2, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-25/oberentfelden-utility-customer-data-copied-at-software
  claim_id: "3ff47d4e36"
  url_or_quote: >-
    copied customer data, mainly customer and address data.
  summary: >-
    The summary drops the notice's hedge. The page says "Nach aktuellem Kenntnisstand handelt es sich insbesondere um Kunden- und Adressdaten" (as far as currently known); the body keeps it ("as far as known"), the summary states the data types as settled. Write "mainly customer and address data as far as known". Page: https://www.oberentfelden.ch/_rte/information/3100051
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "d86f91e708"
  url_or_quote: >-
    and, since 24 December, CVE-2026-139968, through which an unauthenticated attacker may execute Perl code.
  summary: >-
    (low confidence) "Since 24 December" reads as if attacks on CVE-2026-139968 began that day. The source dates only its note: "《2026年12月24日 15:00 追記》 CVE-2026-139968 についても攻撃を観測しています" (note added 24 December: attacks on it are being observed too). The body ("observed by 24 December") and the record summary ("were reported on 24 December") bound it correctly. Write "and, as Six Apart added on 24 December, CVE-2026-139968". Page: https://www.sixapart.jp/movabletype/news/2026/12/22-1100.html
```

## Retro

none: the scope's page block and cached bodies were enough; all pages were short and read once.
