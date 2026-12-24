**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T05:10:45Z · ended_at=2026-12-24T05:14:38Z · duration_seconds=233

## Verification report: 2026-12-24T0355Z-intel (iter2.s6, role post-fix)

### Deltas

- 37 (Forgejo attack chain, Detection): confirmed fixed against the 17.0.5 release notes.
- 38 (rebuild closes the anonymous leak): applied; the new wording has a tense slip, see the F11 on claim 568da87105.
- 39 (reached through Forgejo Actions, signed-in attacker): confirmed fixed against the Forgejo post.
- 40 (before 17.0.5): confirmed fixed in body, Exposure and cves[].affected, matching the EUVD record.
- 41 (a use is not a contributor): NOT applied, sourcing_note still reads 'the only use described in any source is a Forgejo contributor'.
- 61 (Detection citation split between CCB and CERT-FR): confirmed fixed; CCB carries that patching does not remediate historic compromise.
- 62 (record summary relays Evidian's advice): confirmed fixed against CCB.
- 65 (workaround pointer; builds declined as not citable): confirmed, action and section carry CERT-FR's pointer and CERT-FR states it.
- 66 (trusted-networks clause): confirmed removed from the action.
- 70 (translated-from-French label in prose): confirmed removed from running prose.

### F11 Editorial / less-is-more flags

#1 · 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs · claim 48671e96d3 · "the only use described in any source is a Forgejo contributor, against the Forgejo organisation on Codeberg."
  Delta 41 is recorded as applied but the sourcing_note is unchanged: a use is still equated with a contributor. Write "the only use described is by a Forgejo contributor, against the Forgejo organisation on Codeberg".

#2 · 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs · claim 568da87105 · "says anonymous issue search leaked issues in public repositories with private owners until the issue index is rebuilt on the bleve, elasticsearch and meilisearch indexers"
  Introduced by the delta 38 fix: the past tense "leaked ... until the index is rebuilt" reads as closed history, while the release notes say a rebuild "is required for the change to be effective", so an upgraded instance on those indexers still leaks until rebuilt. Write "says that on the bleve, elasticsearch and meilisearch indexers anonymous issue search still leaks such issues until the issue index is rebuilt".

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 33 in scope, 33 with a verdict row (ok 33)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs
  claim_id: "48671e96d3"
  url_or_quote: "the only use described in any source is a Forgejo contributor, against the Forgejo organisation on Codeberg."
  summary: >-
    Delta 41 is recorded as applied but the sourcing_note is unchanged: a use is still equated with a contributor. Write
    "the only use described is by a Forgejo contributor, against the Forgejo organisation on Codeberg".
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/cve-2026-159194-forgejo-actions-pull-request-target-runs
  claim_id: "568da87105"
  url_or_quote: "says anonymous issue search leaked issues in public repositories with private owners until the issue index is rebuilt on the bleve, elasticsearch and meilisearch indexers"
  summary: >-
    Introduced by the delta 38 fix: the past tense "leaked ... until the index is rebuilt" reads as closed history, while the
    release notes say a rebuild "is required for the change to be effective", so an upgraded instance on those indexers still
    leaks until rebuilt. Write "says that on the bleve, elasticsearch and meilisearch indexers anonymous issue search still
    leaks such issues until the issue index is rebuilt".
```

## Retro

The remediation log marks every finding 'applied' with one stock sentence, so delta 41 (not made) only showed on rereading the field; a log line quoting the new text would let a fix be checked at a glance.
none further
