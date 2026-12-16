**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:21:08Z · ended_at=2026-12-16T05:27:10Z · duration_seconds=362

## Verification report: 2026-12-16T0355Z-intel (iter2.s8, role post-fix)

### Deltas

- 36 (HashiCorp repository clause): confirmed fixed. Bulletin 2026-12-15: 'completed our review of identified public and private repository commits and merges affecting main and release branches ... no evidence that any published release was compromised' and 'did not identify evidence of any tampering' in the release channels; entry wording matches. The edit left a missing comma (F11 advisory).
- 38 (restoration date): confirmed fixed. Summary and Exposure now say HashiCorp said on 2026-12-15 it had restored the service; bulletin line 'December 15, 2026 (05:33 UTC) ... We have fully restored service of HCP Terraform'.
- 40 (NetScaler supersession): confirmed fixed. Summary and Defender takeaway now carry the single unconfirmed Defused Cyber report and the SVM check; the X post and The Hacker News read agree. Residual F11: 'stays patch-available rather than exploited' is composition rationale.
- 41 (HashiCorp record summary): confirmed fixed. The record summary now states only restoration with auto-apply off, audit retention to 2026-11-26 until 2026-12-28 and the credential rotation, all in the 2026-12-16 section.

### F3 Citation does not support the claim

#1 · 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated · claim 3a4d3537ef · "(low confidence) "ENISA's EUVD record lists the flaw as exploited since the same day ([ENISA EUVD, 2026-12-07](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593))"; also "The record lists 1.0 through 12.8.0 as affected and 12.9.0 as the fix" (claim 07a1c06fcb)"
  (low confidence) The EUVD page prints 'Published Dec 7, 2026 ... updated Dec 15, 2026, 8:58:23 PM' (a fresh read now prints 'updated Dec 16, 2026, 4:55:21 AM') and the 'Exploited since Dec 15, 2026' stamp can only come from a revision after the 2026-12-07 label date. The clauses describe the living record's current state but do not name the revision; say 'as of its 2026-12-15 update' (or the day read) while keeping the 2026-12-07 label.
  class: revision

### F11 Editorial / less-is-more flags

#2 · 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical · claim 2f980bbac2 · ""Until a vendor or national CERT confirms it, the flaw stays patch-available rather than exploited;" (section Update 2026-12-16T04:48:55Z)"
  Composition rationale and a status-tag name ('patch-available' vs 'exploited', the cves[] status vocabulary) in reader-facing prose; the reader-facing fact is already carried by the preceding sentence ('No other source corroborates the activity'). Cut the clause and keep the SVM exposure check.
  class: exploitation

#3 · 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed · claim 4b0675191f · ""no unauthorized successful release signing from 2026-12-04 to 2026-12-12 no evidence in its review of commits and merges to main and release branches that any published release was compromised""
  The list is missing a separator after '2026-12-12' (the iteration-2 edit replaced '2026-12-08 and' with '2026-12-12'), so two findings run together; the bulletin gives them as separate items (release-signing review 4 to 12 December; repository review). Insert a comma.
  class: date

#4 · 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated · "entities: []"
  The run registered product:onlyoffice-workspace (entities/registry.yaml, first_seen 2026-12-16; run record entities_added) but the entry carries no entities key, so coverage_lookup.py entity 'ONLYOFFICE' lists the registry record and no ENTRY line (HashiCorp resolves to its entry). A later ONLYOFFICE finding keyed by entity will not find this one; add "product:onlyoffice-workspace". The same gap is on the DrayTek and Oracle entries of this run (other shards).
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks 19/20 belong to s1)
Claims: 38 in scope, 38 with a verdict row (F3 1, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: revision
  entry: 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated
  claim_id: "3a4d3537ef"
  url_or_quote: "(low confidence) \"ENISA's EUVD record lists the flaw as exploited since the same day ([ENISA EUVD, 2026-12-07](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-146593))\"; also \"The record lists 1.0 through 12.8.0 as affected and 12.9.0 as the fix\" (claim 07a1c06fcb)"
  summary: "(low confidence) The EUVD page prints 'Published Dec 7, 2026 ... updated Dec 15, 2026, 8:58:23 PM' (a fresh read now prints 'updated Dec 16, 2026, 4:55:21 AM') and the 'Exploited since Dec 15, 2026' stamp can only come from a revision after the 2026-12-07 label date. The clauses describe the living record's current state but do not name the revision; say 'as of its 2026-12-15 update' (or the day read) while keeping the 2026-12-07 label."
- code: F11
  category: editorial-advisory
  class: exploitation
  entry: 2026-12-12/netscaler-adc-and-gateway-bulletin-ctx697390-four-critical
  claim_id: "2f980bbac2"
  url_or_quote: "\"Until a vendor or national CERT confirms it, the flaw stays patch-available rather than exploited;\" (section Update 2026-12-16T04:48:55Z)"
  summary: "Composition rationale and a status-tag name ('patch-available' vs 'exploited', the cves[] status vocabulary) in reader-facing prose; the reader-facing fact is already carried by the preceding sentence ('No other source corroborates the activity'). Cut the clause and keep the SVM exposure check."
- code: F11
  category: editorial-advisory
  class: date
  entry: 2026-12-10/hashicorp-ci-compromise-secret-stealing-workflows-pushed
  claim_id: "4b0675191f"
  url_or_quote: "\"no unauthorized successful release signing from 2026-12-04 to 2026-12-12 no evidence in its review of commits and merges to main and release branches that any published release was compromised\""
  summary: "The list is missing a separator after '2026-12-12' (the iteration-2 edit replaced '2026-12-08 and' with '2026-12-12'), so two findings run together; the bulletin gives them as separate items (release-signing review 4 to 12 December; repository review). Insert a comma."
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-16/cve-2026-142119-onlyoffice-workspace-on-mono-unauthenticated
  url_or_quote: "entities: []"
  summary: "The run registered product:onlyoffice-workspace (entities/registry.yaml, first_seen 2026-12-16; run record entities_added) but the entry carries no entities key, so coverage_lookup.py entity 'ONLYOFFICE' lists the registry record and no ENTRY line (HashiCorp resolves to its entry). A later ONLYOFFICE finding keyed by entity will not find this one; add \"product:onlyoffice-workspace\". The same gap is on the DrayTek and Oracle entries of this run (other shards)."
```

## Retro

The scope file was clean; the one cost was entity-registry linkage, which no claim row covers (entities: [] on the new entry was found only through coverage_lookup entity).
Defused Cyber's X post was already in the body cache, which settled the 'the post does not say' absence claim without a fetch.
A claim row for the entities field would let the entity-key check ride the ledger.
