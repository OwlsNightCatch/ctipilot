**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:23:38Z · ended_at=2026-12-28T05:26:44Z · duration_seconds=186

## Verification report: 2026-12-28T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- #9 (Blackboard registry summary): confirmed fixed.
- #14 (exposure of institutions): confirmed fixed, the second sentence carries the contacted-institutions and no-access-elsewhere statements as the outage page has them.
- #15 (inclusion ground): confirmed, 'offline for customers in every region' is carried by the status page's regional list and Global title.
- #17 (intruders plural): confirmed fixed.
- #18 (US date): confirmed fixed.
- #19, #20 (CVE count and three-flaw scope in body): confirmed fixed for the count; the same sentence now states code execution without the vendor's hedge (finding).
- #21, #22 (title and headline scope): count scope fixed, but the added 'code-execution' drops Pexip's 'potentially' for two of the three (findings).
- #23, #24 (CERT-Bund three of the December flaws): confirmed fixed.
- #25 (Pexip registry summary): confirmed fixed.
- #26 (mitigation scoped to the three): confirmed fixed.
- #27 (KEV citation): catalogue now cited and listed in sources, but the citation also covers the bulletin clause of the same sentence (finding).
- #28 (Proxying Edge Nodes in Exposure): confirmed fixed against the network deployments page.

### F3 Citation does not support the claim

#1 · 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws · claim ae226b19ad · "Pexip Infinity: unauthenticated code-execution flaws on Conferencing Nodes; only 42.2 or 41.3 closes all three"
  Introduced by the fix for the iteration 1 count findings: the headline states code execution flatly, but Pexip says CVE-2026-156884 and CVE-2026-138585 'potentially execute code remotely'; only CVE-2026-138599 'allows' it (https://docs.pexip.com/admin/security_bulletins.htm). 'All three' also has no antecedent in the headline. Fix: 'Pexip Infinity: three flaws could let an unauthenticated attacker run code on Conferencing Nodes; only 42.2 or 41.3 closes all three'.
  class: modality

#2 · 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws · claim 7f98dab3d2 · "Pexip Infinity: three unauthenticated code-execution input validation flaws on Conferencing Nodes (CVE-2026-156884, CVE-2026-138599; CVSS 9.8)"
  Same dropped hedge in the title: CVE-2026-156884, named in it, is 'allows a remote attacker to cause a software abort resulting in denial of service, and potentially execute code remotely'. Fix: name the class without the effect and without a count, e.g. 'Pexip Infinity: unauthenticated input validation flaws on Conferencing Nodes (CVE-2026-156884, CVE-2026-138599; CVSS 9.8)'.
  class: modality

#3 · 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws · claim 332b087333 · "include three unauthenticated code-execution flaws in Pexip's own input validation on Conferencing Nodes"
  The opening body sentence is flat too; the hedge arrives only two sentences later. Fix: 'include three flaws in Pexip's own input validation on Conferencing Nodes that could let an unauthenticated attacker run code.'
  class: modality

#4 · 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws · claim 8c91b216b6 · "No bulletin row reports exploitation, and none of the three was in CISA's catalogue of exploited flaws (release 2026.12.23) ([CISA KEV catalogue, 2026-12-23])"
  The KEV citation added by the fix ends a sentence that also states what Pexip's bulletin rows say, which the CISA feed does not carry (both facts themselves hold: no row reports exploitation, none of the three is in release 2026.12.23). Fix: end the first clause with its own bulletin citation, '... reports exploitation ([Pexip security bulletins](https://docs.pexip.com/admin/security_bulletins.htm)), and none of the three ...'.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 4, editorial: 0, advisory: 0)

Coverage: no missed angle found (whole-run coverage belongs to shard s1)
Claims: 33 in scope, 33 with a verdict row (F3 4, ok 29)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws
  claim_id: "ae226b19ad"
  url_or_quote: "Pexip Infinity: unauthenticated code-execution flaws on Conferencing Nodes; only 42.2 or 41.3 closes all three"
  summary: "Introduced by the fix for the iteration 1 count findings: the headline states code execution flatly, but Pexip says CVE-2026-156884 and CVE-2026-138585 'potentially execute code remotely'; only CVE-2026-138599 'allows' it (https://docs.pexip.com/admin/security_bulletins.htm). 'All three' also has no antecedent in the headline. Fix: 'Pexip Infinity: three flaws could let an unauthenticated attacker run code on Conferencing Nodes; only 42.2 or 41.3 closes all three'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws
  claim_id: "7f98dab3d2"
  url_or_quote: "Pexip Infinity: three unauthenticated code-execution input validation flaws on Conferencing Nodes (CVE-2026-156884, CVE-2026-138599; CVSS 9.8)"
  summary: "Same dropped hedge in the title: CVE-2026-156884, named in it, is 'allows a remote attacker to cause a software abort resulting in denial of service, and potentially execute code remotely'. Fix: name the class without the effect and without a count, e.g. 'Pexip Infinity: unauthenticated input validation flaws on Conferencing Nodes (CVE-2026-156884, CVE-2026-138599; CVSS 9.8)'."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws
  claim_id: "332b087333"
  url_or_quote: "include three unauthenticated code-execution flaws in Pexip's own input validation on Conferencing Nodes"
  summary: "The opening body sentence is flat too; the hedge arrives only two sentences later. Fix: 'include three flaws in Pexip's own input validation on Conferencing Nodes that could let an unauthenticated attacker run code.'"
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws
  claim_id: "8c91b216b6"
  url_or_quote: "No bulletin row reports exploitation, and none of the three was in CISA's catalogue of exploited flaws (release 2026.12.23) ([CISA KEV catalogue, 2026-12-23])"
  summary: "The KEV citation added by the fix ends a sentence that also states what Pexip's bulletin rows say, which the CISA feed does not carry (both facts themselves hold: no row reports exploitation, none of the three is in release 2026.12.23). Fix: end the first clause with its own bulletin citation, '... reports exploitation ([Pexip security bulletins](https://docs.pexip.com/admin/security_bulletins.htm)), and none of the three ...'."
```

## Retro

The Blackboard status page extract prints no date on its updates, so 'its 27 December update' needed the raw HTML timestamps; printing data-datetime-unix values in the extract would save the step.
