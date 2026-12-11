**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:32:16Z · ended_at=2026-12-11T05:40:54Z · duration_seconds=518

## Verification report: 2026-12-11T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1. N-able CVE-2026-125958 fixed build: confirmed fixed; Rapid7 (modified 2026-12-07) says 'N-central 2026.4 Hotfix 5 (version 2026.4.1.57)', CVSSv4 7.5, PoC against 2026.3.1.10
- 3. DGFiP 678,000 attribution: applied in the analysis, but the added 'ministry's August count of 678,000' sits in a clause cited only to The Register, which does not carry it (new F3, claim 6b0379d077)
- 4. DGFiP Silicon.fr 13 August date: confirmed dropped; the clause now says only that DGFiP learned of the attack from the attacker's claim, which CNIL and Silicon.fr both state
- 6. N-able action cut: confirmed, the hunt and rationale are out of actions[0]; the remaining Legacy API check is raised as a low-confidence F9
- 7. FortiWeb new entry (other shard): the run record's note holds, Fortinet FG-IR-26-280 read through WebFetch carries 'Known Exploited: No'
- 14. PAN-OS CISA source/evidence/tag: confirmed; the CISA alert lists CVE-2026-0342 (KEV added 2026-12-10 per the cisa-kev recipe) and the evidence quote is verbatim
- 15. PAN-OS sourcing_note rewrite: now agrees with the KEV status, but reads as self-contradictory ('only source' beside a CISA source, 'no national CERT' beside CISA); filed as F11

### F3 Citation does not support the claim

#1 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 6b0379d077 · "ZeroBytes advertised the database as containing details of more than 2 million French taxpayers — against the ministry's August count of 678,000 — and claimed ... ([The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885))"
  The iteration-1 fix added 'the ministry's August count of 678,000' inside a clause whose only citation is The Register. The Register page (read fresh) carries the 2 million claim, the MFA-bypass claim and the retained-access claim, and never states 678,000 or any ministry count; that figure is on presse.economie.gouv.fr ('un total de 678 000 particuliers et professionnels'). Add a ministry citation after the aside, or cite the ministry for that figure.
  class: count

#2 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 278f7e44d1 · "at the e-contacts application and the professional cadastral-data server (SPDC), and states that fiscal and cadastral data of more than one million individuals and professionals were stolen ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip))"
  The CNIL page says 'le serveur professionnel des données cadastrales' and never uses the abbreviation SPDC (grep of the cached body and raw page finds no 'SPDC'); the abbreviation appears only on the Silicon.fr page. Low severity: drop '(SPDC)' from this CNIL-cited clause or introduce it in the Silicon.fr paragraph where 'the SPDC' is first used.
  class: scope

### F8 Needs more research

#3 · 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities · claim 025ac7b300 · "Mitel revised MISA-2026-0015 to revision 2.0 on 2026-12-10: ... the MiVB SVI affected-version row now reads R2.1.0.9 and earlier where revision 1.0 read R2.1.0.9-2 and earlier, and security updates are still in development."
  Revision-bound clause that does not say what it rests on. Mitel's revision history (read in the cached body) lists revision 2.0 only as 'Solution updated with additional compatibility for MiCollab hardening script.' and no archived copy of revision 1.0 was reachable, so the R2.1.0.9-2 reading of revision 1.0 rests solely on the CERT-FR and Canadian Cyber Centre relays of 2026-12-03. The section clause carries 'as CERT-FR relayed it'; the record summary states it as Mitel's own revision. Verdict unreadable; reword the summary to 'where CERT-FR's relay of revision 1.0 read R2.1.0.9-2 and earlier' and do not present it as a change Mitel's history lists.
  class: revision

### F9 Surface contradiction

#5 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim b93bee0cea · "(low confidence) actions[0]: '... and confirm the Legacy API is disabled and not reachable from the internet.' Defender takeaway: '... because Hotfix 2 did not stop 4EverAble2Shell, 19 of the 21 compromised servers already ran it ... and N-able does not say a later hotfix fixes it'"
  (low confidence) Field Effect (cited in the entry) says 'HF3 permanently removes the Legacy API, which closes the configuration that the 4EverAble2Shell chain relied on ... Upgrading to HF3 is now the primary control and supersedes the interim step of disabling the Legacy API', and N-able's remediation page says 'HF3 also permanently removes access to the Legacy API'. The entry keeps the Legacy API check for servers it also tells to move to Hotfix 5 and does not mention Field Effect's reading. Either state that reading beside the hedge or drop the now-redundant check from actions[0].
  class: fix

### F11 Editorial / less-is-more flags

#4 · 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw · claim 64fa63b8f5 · "The vendor advisory is the only source, and it speaks of exploit attempts on its own product without a count, a target or an actor. CISA added the flaw to its catalogue on 2026-12-10 without naming its evidence, and as of that date no national CERT had relayed it."
  Reader-facing wording reads as self-contradictory: sources[] now lists the CISA alert beside the PSIRT page ('the only source'), and CISA is itself a national CERT that published the KEV alert ('no national CERT had relayed it'). Say 'the vendor advisory is the only source for the exploitation report' and 'no national CERT other than CISA had issued an advisory'. A WebSearch for CERT-FR, NCSC, BSI and CERT-EU advisories on the CVE found none, so the absence itself is not contradicted.
  class: attribution

### F16 Org-triage or priority miscalibration

#6 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · "(low confidence) priority: high; event_date: 2026-08-14"
  (low confidence) The entry stays 'high' with its underlying event 119 days old, a French single-victim breach with no Swiss nexus, and this fire's delta is a regulator's list of control failures with no new technique or actor and no decision within 7 days. The check-13 list calls 'a single-victim event older than 30 days' on a high F16, though the entry also tracks the wider ZeroBytes thread, so the call is advisory.
  class: scope

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 3)

Coverage: no missed angle found (checked the KEV window, which the run covers, and two WebSearches for in-window exploited flaws and Swiss public-sector incidents; no plausible in-window source named)
Claims: 54 in scope, 54 with a verdict row (F3 2, ok 51, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: count
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: 6b0379d077
  url_or_quote: "ZeroBytes advertised the database as containing details of more than 2 million French taxpayers — against the ministry's August count of 678,000 — and claimed ... ([The Register, 2026-08-14](https://www.theregister.com/security/2026/08/14/french_tax_authority_admits_data_heist_after_crook_touts_2m_records/5287885))"
  summary: "The iteration-1 fix added 'the ministry's August count of 678,000' inside a clause whose only citation is The Register. The Register page (read fresh) carries the 2 million claim, the MFA-bypass claim and the retained-access claim, and never states 678,000 or any ministry count; that figure is on presse.economie.gouv.fr ('un total de 678 000 particuliers et professionnels'). Add a ministry citation after the aside, or cite the ministry for that figure."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: 278f7e44d1
  url_or_quote: "at the e-contacts application and the professional cadastral-data server (SPDC), and states that fiscal and cadastral data of more than one million individuals and professionals were stolen ([CNIL, 2026-12-10](https://www.cnil.fr/fr/mise-en-demeure-dgfip))"
  summary: "The CNIL page says 'le serveur professionnel des données cadastrales' and never uses the abbreviation SPDC (grep of the cached body and raw page finds no 'SPDC'); the abbreviation appears only on the Silicon.fr page. Low severity: drop '(SPDC)' from this CNIL-cited clause or introduce it in the Silicon.fr paragraph where 'the SPDC' is first used."
- code: F8
  category: needs-more-research
  class: revision
  entry: 2026-12-04/mitel-misa-2026-0015-micollab-and-mivb-svi-vulnerabilities
  claim_id: 025ac7b300
  url_or_quote: "Mitel revised MISA-2026-0015 to revision 2.0 on 2026-12-10: ... the MiVB SVI affected-version row now reads R2.1.0.9 and earlier where revision 1.0 read R2.1.0.9-2 and earlier, and security updates are still in development."
  summary: "Revision-bound clause that does not say what it rests on. Mitel's revision history (read in the cached body) lists revision 2.0 only as 'Solution updated with additional compatibility for MiCollab hardening script.' and no archived copy of revision 1.0 was reachable, so the R2.1.0.9-2 reading of revision 1.0 rests solely on the CERT-FR and Canadian Cyber Centre relays of 2026-12-03. The section clause carries 'as CERT-FR relayed it'; the record summary states it as Mitel's own revision. Verdict unreadable; reword the summary to 'where CERT-FR's relay of revision 1.0 read R2.1.0.9-2 and earlier' and do not present it as a change Mitel's history lists."
- code: F11
  category: editorial-advisory
  class: attribution
  entry: 2026-12-10/cve-2026-0342-palo-alto-networks-pan-os-saml-signature-flaw
  claim_id: 64fa63b8f5
  url_or_quote: "The vendor advisory is the only source, and it speaks of exploit attempts on its own product without a count, a target or an actor. CISA added the flaw to its catalogue on 2026-12-10 without naming its evidence, and as of that date no national CERT had relayed it."
  summary: "Reader-facing wording reads as self-contradictory: sources[] now lists the CISA alert beside the PSIRT page ('the only source'), and CISA is itself a national CERT that published the KEV alert ('no national CERT had relayed it'). Say 'the vendor advisory is the only source for the exploitation report' and 'no national CERT other than CISA had issued an advisory'. A WebSearch for CERT-FR, NCSC, BSI and CERT-EU advisories on the CVE found none, so the absence itself is not contradicted."
- code: F9
  category: surface-contradiction
  class: fix
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: b93bee0cea
  url_or_quote: "(low confidence) actions[0]: '... and confirm the Legacy API is disabled and not reachable from the internet.' Defender takeaway: '... because Hotfix 2 did not stop 4EverAble2Shell, 19 of the 21 compromised servers already ran it ... and N-able does not say a later hotfix fixes it'"
  summary: "(low confidence) Field Effect (cited in the entry) says 'HF3 permanently removes the Legacy API, which closes the configuration that the 4EverAble2Shell chain relied on ... Upgrading to HF3 is now the primary control and supersedes the interim step of disabling the Legacy API', and N-able's remediation page says 'HF3 also permanently removes access to the Legacy API'. The entry keeps the Legacy API check for servers it also tells to move to Hotfix 5 and does not mention Field Effect's reading. Either state that reading beside the hedge or drop the now-redundant check from actions[0]."
- code: F16
  category: org-triage
  class: scope
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  url_or_quote: "(low confidence) priority: high; event_date: 2026-08-14"
  summary: "(low confidence) The entry stays 'high' with its underlying event 119 days old, a French single-victim breach with no Swiss nexus, and this fire's delta is a regulator's list of control failures with no new technique or actor and no decision within 7 days. The check-13 list calls 'a single-victim event older than 30 days' on a high F16, though the entry also tracks the wider ZeroBytes thread, so the call is advisory."
```

## Retro

The revision_bound flag on Mitel clauses had no reachable earlier state (archive.org reset the connection, jina credit exhausted); a cached rev-1.0 body saved by the first fire would settle such claims cheaply.
Passages for absence and abbreviation checks (SPDC, 678,000) were not located by the scope; a per-token grep of the cited page caught both, so a per-clause token list in the scope would speed this.
none beyond that; one page grep per source was enough for 54 claims.
