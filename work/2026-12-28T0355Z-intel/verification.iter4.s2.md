**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-28T05:38:29Z · ended_at=2026-12-28T05:47:06Z · duration_seconds=517

## Verification report: 2026-12-28T0355Z-intel (iter4.s2, role confirmation)

### F3 Citation does not support the claim

#1 · 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws · claim 1c75a40318 · "privately addressed Transcoding Nodes are reached through publicly-routable Proxying Edge Nodes (https://docs.pexip.com/admin/network_deployments.htm)"
  The page only recommends this ('we recommend that you deploy publicly-routable Proxying Edge Nodes'), and in its own third-party call control scenario external SIP and H.323 endpoints reach the privately addressed Transcoding Nodes 'via a firewall traversal / video call control solution such as a Cisco VCS', not via Proxying Edge Nodes. Fix: 'for privately addressed Transcoding Nodes Pexip recommends publicly-routable Proxying Edge Nodes, which are Conferencing Nodes too'.
  class: modality

### F11 Editorial / less-is-more flags

#2 · 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws · "CERT-Bund warned on 2026-12-22 that three of the December flaws can cause denial of service and potentially code execution"
  This introduces a second, different set of three (CERT-Bund lists CVE-2026-138584, -138585, -156884, and Pexip rates -138584 denial of service only) between 'Of the three' and 'none of the three', so a reader cannot tell which three are meant, and it changes no decision. Fix: cut the sentence and the CERT-Bund body citation (the source and the sourcing note can stay), or keep it out of the run of 'three' sentences. The freed words could carry Pexip's stopgap for CVE-2026-145753 on 41.x (chat can be disabled; Webapp3 is not affected).

#3 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · "**Exposure:** organisations that use or used Basware for incoming or outgoing invoices, and suppliers and customers whose data passed through it."
  The routine entry's main analysis is 123 words against a bound of 100 (gate word-budget note), and the Exposure line largely repeats the opening condition of actions[0] ('If your organisation uses or has used Basware for incoming or outgoing invoices'). Fix: cut the line, or keep only the suppliers-and-customers clause in the first paragraph.

#4 · 2026-12-28/basware-intruders-took-historical-supplier-and-invoice · "https://www.cyberattaque.org/basware-pirate-une-cyberattaque-frappe-un-geant-mondial-de-la-facturation-electronique/"
  (low confidence) The entry says nothing about a service disruption, but this secondary aggregator (2026-12-24), not cited by the entry, says several Basware services have been unavailable since the attack, disrupting reception and processing of supplier invoices ('Plusieurs services de Basware ont depuis été rendus indisponibles'). For a user of the service this matters. Fix only if a customer or Basware statement carries it: add one clause with that citation.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 3)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 34 in scope, 34 with a verdict row (F3 1, ok 33)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws
  claim_id: "1c75a40318"
  url_or_quote: "privately addressed Transcoding Nodes are reached through publicly-routable Proxying Edge Nodes (https://docs.pexip.com/admin/network_deployments.htm)"
  summary: "The page only recommends this ('we recommend that you deploy publicly-routable Proxying Edge Nodes'), and in its own third-party call control scenario external SIP and H.323 endpoints reach the privately addressed Transcoding Nodes 'via a firewall traversal / video call control solution such as a Cisco VCS', not via Proxying Edge Nodes. Fix: 'for privately addressed Transcoding Nodes Pexip recommends publicly-routable Proxying Edge Nodes, which are Conferencing Nodes too'."
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/pexip-infinity-three-unauthenticated-input-validation-flaws
  url_or_quote: "CERT-Bund warned on 2026-12-22 that three of the December flaws can cause denial of service and potentially code execution"
  summary: "This introduces a second, different set of three (CERT-Bund lists CVE-2026-138584, -138585, -156884, and Pexip rates -138584 denial of service only) between 'Of the three' and 'none of the three', so a reader cannot tell which three are meant, and it changes no decision. Fix: cut the sentence and the CERT-Bund body citation (the source and the sourcing note can stay), or keep it out of the run of 'three' sentences. The freed words could carry Pexip's stopgap for CVE-2026-145753 on 41.x (chat can be disabled; Webapp3 is not affected)."
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  url_or_quote: "**Exposure:** organisations that use or used Basware for incoming or outgoing invoices, and suppliers and customers whose data passed through it."
  summary: "The routine entry's main analysis is 123 words against a bound of 100 (gate word-budget note), and the Exposure line largely repeats the opening condition of actions[0] ('If your organisation uses or has used Basware for incoming or outgoing invoices'). Fix: cut the line, or keep only the suppliers-and-customers clause in the first paragraph."
- code: F11
  category: editorial-advisory
  entry: 2026-12-28/basware-intruders-took-historical-supplier-and-invoice
  url_or_quote: "https://www.cyberattaque.org/basware-pirate-une-cyberattaque-frappe-un-geant-mondial-de-la-facturation-electronique/"
  summary: "(low confidence) The entry says nothing about a service disruption, but this secondary aggregator (2026-12-24), not cited by the entry, says several Basware services have been unavailable since the attack, disrupting reception and processing of supplier invoices ('Plusieurs services de Basware ont depuis été rendus indisponibles'). For a user of the service this matters. Fix only if a customer or Basware statement carries it: add one clause with that citation."
```

## Retro

The brief gives the gate result as counts plus PASS lines only; reading the word-budget notes meant rerunning check_run.py, which exceeded the 120 s foreground limit. Printing the NOTE lines of the shard's entries in the brief would avoid it.
The Pexip bulletin extract holds each table row as one very long line, so the row reads were the largest cost; a per-CVE row recipe in fetch_source.py would cut it.
