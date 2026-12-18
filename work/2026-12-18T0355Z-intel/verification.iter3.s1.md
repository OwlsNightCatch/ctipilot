**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-18T05:20:06Z · ended_at=2026-12-18T05:25:24Z · duration_seconds=318

## Verification report: 2026-12-18T0355Z-intel (iter3.s1, role post-fix)

### Deltas

- 1. F9 revision (Mitel 2026-12-18 section and record summary on the hardening-script versions): confirmed fixed. Section now says the revised page no longer names the hardening script for MiCollab v10.2 SP1 FP2 and v9.8 SP3 FP2, which revision 2.0 had listed, and the record summary says the same; cached and fresh rev 3.0 page carry no v10.2, v9.8, SP1, SP3 or FP2; revision 2.0 content rests on the page's own revision-history row and the 2026-12-11 fire's recorded read; no withdrawal is claimed; nothing new introduced.

### F11 Editorial / less-is-more flags

#2 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · "**Exposure:** ... Several confirmed flaws need no login and sit in conferencing, so reachability of the conferencing web components decides exposure."
  (low confidence) The three confirmed unauthenticated flaws (CVE-2026-146888, CVE-2026-146879, CVE-2026-155111) are AWV conferencing flaws, but the same body lists unauthenticated NuPoint command injections (CVE-2026-155121, CVE-2026-155120 at 10.0, CVE-2026-155119 at 9.8) and the authenticated MiCollab Client Service upload (CVE-2026-146868, also MiVB SVI), whose exposure is decided by NuPoint and Client Service reachability. "decides exposure" over-generalises the inference. Consider "for the confirmed unauthenticated flaws" or naming NuPoint and the Client Service beside conferencing.
  class: scope

### F14 Quantifier without source

#1 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · claim 866982b4fd · "**Detection:** Mitel publishes no indicators or log guidance; from the CVE descriptions, hunt for commands spawned by the web-server processes of AWV"
  (low confidence) The cached advisory (https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015) carries no indicator, IOC, log or detection wording (grep of the cached body and raw page), but "Mitel publishes no ..." is wider than the page read: the advisory sends readers to KB000129466 for "instructions", "mitigations and workarounds" and says the KB article "will be updated as new information becomes available", and that article is a login-walled ServiceNow shell I could not read. Bound it to what was read, for example "The advisory carries no indicators or log guidance".
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (post-fix pass, whole-run checks not run)
Claims: 41 in scope, 41 with a verdict row (F14 1, ok 40)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  claim_id: "866982b4fd"
  url_or_quote: "**Detection:** Mitel publishes no indicators or log guidance; from the CVE descriptions, hunt for commands spawned by the web-server processes of AWV"
  summary: >-
    (low confidence) The cached advisory (https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015)
    carries no indicator, IOC, log or detection wording (grep of the cached body and raw page), but "Mitel publishes no ..."
    is wider than the page read: the advisory sends readers to KB000129466 for "instructions", "mitigations and workarounds"
    and says the KB article "will be updated as new information becomes available", and that article is a login-walled
    ServiceNow shell I could not read. Bound it to what was read, for example "The advisory carries no indicators or log guidance".
- code: F11
  category: editorial-advisory
  class: scope
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  url_or_quote: "**Exposure:** ... Several confirmed flaws need no login and sit in conferencing, so reachability of the conferencing web components decides exposure."
  summary: >-
    (low confidence) The three confirmed unauthenticated flaws (CVE-2026-146888, CVE-2026-146879, CVE-2026-155111) are AWV
    conferencing flaws, but the same body lists unauthenticated NuPoint command injections (CVE-2026-155121, CVE-2026-155120
    at 10.0, CVE-2026-155119 at 9.8) and the authenticated MiCollab Client Service upload (CVE-2026-146868, also MiVB SVI),
    whose exposure is decided by NuPoint and Client Service reachability. "decides exposure" over-generalises the
    inference. Consider "for the confirmed unauthenticated flaws" or naming NuPoint and the Client Service beside conferencing.
```

## Retro

The ledger's absence-claim mention lists for the Detection claim searched Client, AWV, MiCollab and CVE instead of indicator, log or IOC; choosing the limit's own terms would save a separate grep.
A revision-bound claim whose earlier page state is gone (no archive snapshot) could carry a pointer to the earlier fire's verifier passage, which settled the rev 2.0 wording here.
