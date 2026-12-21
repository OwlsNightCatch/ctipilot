**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-21T04:35:27Z · ended_at=2026-12-21T04:39:13Z · duration_seconds=226

## Verification report: 2026-12-21T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1 (F3 Quantum Exposure clause): confirmed fixed. Exposure now cites the EUVD record for 'Affected products: Quantum CatDV <10.8.1' and the downloads page for 'customers with public-facing CatDV Server instances upgrade ... urgently'.
- 2 (F18 Keycloak action window): confirmed fixed. actions[0] reviews events 'for the period it ran a build below the fixed ones', matching the Defender takeaway and Censys's 'reachable while unpatched' window; no new defect.
- 3 (F11 Quantum entities): confirmed fixed. entities: [product:quantum-catdv-server], matching entities_added in the run record.
- 4 (F11 'No further CVE'): confirmed fixed. Body and summary say the bulletin names no CVE and the CVE record lists the bulletin as a reference; EUVD References block lists both Quantum URLs; the CatDV bulletin item carries no CVE id.
- 5 (F11 Keycloak record summary, identity-provider delta): confirmed fixed. Record summary now carries the easy-to-obtain identity-provider account delta (BleepingComputer: 'can be easy to obtain in setups that allow users to log in using publicly available identity providers or offer self-service registration'). One smaller omission remains, logged as an F11 advisory (logging limitation).
- 6 (F11 run-record New note): confirmed fixed. The note now says the bulletin is the primary for exploitation and the administrator accounts, the CVE record (EUVD) carries the fix version, score and pre-auth vector, and the pages print no day; all hold against the cached pages and the cve-record lookup (CNA mitre cvssV3_1 9.1, PR:N, affected 0 < 10.8.1).

### F11 Editorial / less-is-more flags

#1 · 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · claim 3aba35737f · "BleepingComputer reports on 2026-12-20, citing unnamed incident responders, that CVE-2026-127227 is suspected to have provided initial access in attacks"
  Record summary leaves out a delta the 2026-12-21 section states and cites: BleepingComputer's 'limitations in Keycloak's logging have made it difficult for investigators to conclusively determine whether the flaw was used to breach the organizations'. The caveat qualifies how far 'suspected' can be tested from event logs, and the Detection line still points defenders at those logs. Optional: add the logging limit to the record summary (and one clause to Detection).
  class: revision

### Verdict

CLEAN

Coverage: no missed angle found (post-fix pass, whole-run checks not run)
Claims: 25 in scope, 25 with a verdict row (ok 25)

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering
  claim_id: "3aba35737f"
  url_or_quote: "BleepingComputer reports on 2026-12-20, citing unnamed incident responders, that CVE-2026-127227 is suspected to have provided initial access in attacks"
  summary: "Record summary leaves out a delta the 2026-12-21 section states and cites: BleepingComputer's 'limitations in Keycloak's logging have made it difficult for investigators to conclusively determine whether the flaw was used to breach the organizations'. The caveat qualifies how far 'suspected' can be tested from event logs, and the Detection line still points defenders at those logs. Optional: add the logging limit to the record summary (and one clause to Detection)."
```

## Retro

The Quantum bulletin page extract is a multi-bulletin index, so an absence claim about 'the bulletin' needs the CatDV item's lines read by hand (the ledger's mentions lines only covered the EUVD page).
None otherwise: the scope's page block and the cached bodies answered every claim in two greps and two reads.
