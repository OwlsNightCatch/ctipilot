**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-16T05:37:52Z · ended_at=2026-12-16T05:44:20Z · duration_seconds=388

## Verification report: 2026-12-16T0355Z-intel (iter3.s4, role post-fix)

### Deltas

- 14 (FortiWeb, Censys-cited sentence with sources-disagree clause): fixed in the takeaway, which no longer carries it, but the update section's Censys-cited sentence still ends "which leaves the disagreement with NCSC-CH unresolved" (finding on claim 7c1a9db546, low confidence).
- 15 (FortiWeb reachable wording): confirmed fixed, action 2 and the takeaway now say "reachable while it ran an affected build", as Censys does.
- 16 (TYPO3 Exposure): confirmed fixed, Exposure names `enableGeneratorPhp`, and EXT-SA-054 carries "Only installations with the PHP file generator (`enableGeneratorPhp`) enabled are affected."
- 17 (TYPO3 summary bound): confirmed fixed, the summary names the sendCacheControlHeaderRedirectAfterCacheTimeout setting and "the default since 15.2.0", as EXT-SA-054 states.
- 19 (TYPO3 takeaway 'until then'): confirmed fixed, the takeaway now says to rotate the secrets after updating, cited to SA-2026-035 (which says the flaw disclosed environment variables and the site configuration without authentication).
- 23 (Brotli affected/fixed/Exposure for Schneider and Oracle): applied; the Oracle rows (JD Edwards 9.2.0.0-9.2.26.6, Communications PIC 10.4.0.4.1-10.4.0.4.4 and 10.5.0.3.0, remote without auth, 9.8) and the Schneider product list match the pages, but the new Schneider label "(2026-12-15)" in cves[].fixed dates the vendor advisory to CISA's republication (finding on claim 51e1dbb7e7).

### F3 Citation does not support the claim

#1 · 2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo · claim 51e1dbb7e7 · "cves[CVE-2026-111497].fixed: "Schneider Electric (2026-12-15): EcoSUI WebHMI 5.1.0.0 through customer support, Microsoft .NET updates for the Windows-based Pro-face units, remediation planned for the other listed products""
  The label dates Schneider's advisory and fix 2026-12-15, but the cited CSAF (ICSA-26-349-03) gives "initial_release_date": "2026-12-08T08:00:00.000000Z" (revision 1, "Original Release") and dates only the CISA republication 2026-12-15 (revision 2, "Initial CISA Republication of Schneider Electric CPCERT SEVD-2026-342-01 advisory"). The sibling labels in the same field ("Apple (2026-11-09)") are the vendor's own release dates. Name it "Schneider Electric (advisory of 2026-12-08, republished by CISA on 2026-12-15)" or drop the date.
  class: date

#2 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim 7c1a9db546 · ""Censys writes that Fortinet lists the flaw as not known to be exploited and that no public reports of exploitation were found as of 2026-12-15, which leaves the disagreement with NCSC-CH unresolved ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/))""
  (low confidence) The Censys page carries only "Fortinet lists the flaw as not known to be exploited, and no public reports of exploitation were found as of December 15, 2026" and never mentions NCSC-CH; the clause "which leaves the disagreement with NCSC-CH unresolved" is the entry's own inference sitting under a Censys citation, the same shape iteration 2 removed from the takeaway. End the cited clause at "2026-12-15" and state the open disagreement as uncited analysis, or cite the NCSC-CH post for it.
  class: attribution

### F8 Needs more research

#4 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 30225bd8df · "**Detection:** "web logs for form submissions whose field values contain template-placeholder syntax, requests that try to set the application context, and requests with PHP-like content in the URI""
  The Detection line leaves out the discriminators the cited advisories give a SIEM author: SA-2026-040 says the context is taken from "the `TYPO3-Context` HTTP request header" (the entry never names the header, only "requests that try to set the application context"), and SA-2026-035 gives the placeholder form "such as `{request.serverParams}`" (the entry says only "template-placeholder syntax"). A Tier 2 hunter cannot write either rule without re-reading the advisories. Name the header and the placeholder pattern, cited to SA-2026-040 and SA-2026-035.

### F11 Editorial / less-is-more flags

#5 · 2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure · claim 496c6e8935 · "sourcing_note: "The other core advisories of the same release (SA-2026-037 to 039 and 041 to 044) were not read.""
  Reader-facing sourcing_note carries a process statement ("were not read"). The advisories exist (read fresh: 037, 038, 039, 041 to 044 all dated 2026-12-15, SA-037 rated High), so say what the entry covers instead, for example "The same release carries further core advisories (SA-2026-037 to 039 and 041 to 044) that this entry does not cover."

#6 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim a0b470caca · ""It repeats the fixed builds 8.0.6, 7.6.10, 7.4.14 and 7.2.13 and that 7.4.13 is not fixed ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).""
  The sentence restates the fixed builds and the 7.4.13 point the 2026-12-15T04:34:05Z update section already carries, so it is no new delta and only pads the new section; cut it (the PoC and persistence paragraphs are the delta).

### F12 Single-source item without its flag

#3 · 2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path · claim 620bbdb530 · "sourcing_note: "Fortinet owns the record, the fix and the exploitation field; NCSC-CH and ENISA's record restate its advisory, so the assessor is one.""
  (low confidence) The update added Censys as a fourth source, and the proof-of-concept report, the account-persistence advice and the tool for scanning and exploitation at scale rest on Censys alone (no GitHub or second source is cited), yet the unchanged sourcing_note says only that the assessor is one and never names Censys. Add one sentence of provenance (the PoC and persistence claims are Censys's own report); the single-source value can stay.
  class: scope

### Verdict

NEEDS_FIXES (truth: 1, editorial: 1, advisory: 4)

Coverage: no missed angle found
Claims: 39 in scope, 39 with a verdict row (F12 1, F3 2, ok 36)

### Findings summary (machine-readable)

```yaml
- code: "F3"
  category: "claim-not-supported"
  class: "date"
  entry: "2026-11-07/cve-2026-111497-brotli-desigo-cc-mitel-openscape-cisco-duo"
  claim_id: "51e1dbb7e7"
  url_or_quote: "cves[CVE-2026-111497].fixed: \"Schneider Electric (2026-12-15): EcoSUI WebHMI 5.1.0.0 through customer support, Microsoft .NET updates for the Windows-based Pro-face units, remediation planned for the other listed products\""
  summary: "The label dates Schneider's advisory and fix 2026-12-15, but the cited CSAF (ICSA-26-349-03) gives \"initial_release_date\": \"2026-12-08T08:00:00.000000Z\" (revision 1, \"Original Release\") and dates only the CISA republication 2026-12-15 (revision 2, \"Initial CISA Republication of Schneider Electric CPCERT SEVD-2026-342-01 advisory\"). The sibling labels in the same field (\"Apple (2026-11-09)\") are the vendor's own release dates. Name it \"Schneider Electric (advisory of 2026-12-08, republished by CISA on 2026-12-15)\" or drop the date."
- code: "F3"
  category: "claim-not-supported"
  class: "attribution"
  entry: "2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path"
  claim_id: "7c1a9db546"
  url_or_quote: "\"Censys writes that Fortinet lists the flaw as not known to be exploited and that no public reports of exploitation were found as of 2026-12-15, which leaves the disagreement with NCSC-CH unresolved ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/))\""
  summary: "(low confidence) The Censys page carries only \"Fortinet lists the flaw as not known to be exploited, and no public reports of exploitation were found as of December 15, 2026\" and never mentions NCSC-CH; the clause \"which leaves the disagreement with NCSC-CH unresolved\" is the entry's own inference sitting under a Censys citation, the same shape iteration 2 removed from the takeaway. End the cited clause at \"2026-12-15\" and state the open disagreement as uncited analysis, or cite the NCSC-CH post for it."
- code: "F12"
  category: "single-source-flag-missing"
  class: "scope"
  entry: "2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path"
  claim_id: "620bbdb530"
  url_or_quote: "sourcing_note: \"Fortinet owns the record, the fix and the exploitation field; NCSC-CH and ENISA's record restate its advisory, so the assessor is one.\""
  summary: "(low confidence) The update added Censys as a fourth source, and the proof-of-concept report, the account-persistence advice and the tool for scanning and exploitation at scale rest on Censys alone (no GitHub or second source is cited), yet the unchanged sourcing_note says only that the assessor is one and never names Censys. Add one sentence of provenance (the PoC and persistence claims are Censys's own report); the single-source value can stay."
- code: "F8"
  category: "needs-more-research"
  entry: "2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure"
  claim_id: "30225bd8df"
  url_or_quote: "**Detection:** \"web logs for form submissions whose field values contain template-placeholder syntax, requests that try to set the application context, and requests with PHP-like content in the URI\""
  summary: "The Detection line leaves out the discriminators the cited advisories give a SIEM author: SA-2026-040 says the context is taken from \"the `TYPO3-Context` HTTP request header\" (the entry never names the header, only \"requests that try to set the application context\"), and SA-2026-035 gives the placeholder form \"such as `{request.serverParams}`\" (the entry says only \"template-placeholder syntax\"). A Tier 2 hunter cannot write either rule without re-reading the advisories. Name the header and the placeholder pattern, cited to SA-2026-040 and SA-2026-035."
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-16/typo3-december-2026-releases-unauthenticated-disclosure"
  claim_id: "496c6e8935"
  url_or_quote: "sourcing_note: \"The other core advisories of the same release (SA-2026-037 to 039 and 041 to 044) were not read.\""
  summary: "Reader-facing sourcing_note carries a process statement (\"were not read\"). The advisories exist (read fresh: 037, 038, 039, 041 to 044 all dated 2026-12-15, SA-037 rated High), so say what the entry covers instead, for example \"The same release carries further core advisories (SA-2026-037 to 039 and 041 to 044) that this entry does not cover.\""
- code: "F11"
  category: "editorial-advisory"
  entry: "2026-12-11/cve-2026-142383-fortinet-fortiweb-unauthenticated-gui-path"
  claim_id: "a0b470caca"
  url_or_quote: "\"It repeats the fixed builds 8.0.6, 7.6.10, 7.4.14 and 7.2.13 and that 7.4.13 is not fixed ([Censys, 2026-12-15](https://censys.com/advisory/cve-2026-142383/)).\""
  summary: "The sentence restates the fixed builds and the 7.4.13 point the 2026-12-15T04:34:05Z update section already carries, so it is no new delta and only pads the new section; cut it (the PoC and persistence paragraphs are the delta)."
```

## Retro

The Fortinet PSIRT cached extract drops the sidebar table (CVSS, Known Exploited), so the raw html had to be read a second time before the summary's CVSS and exploitation claims could be settled.
A CSAF-backed claim (the Schneider republication) needed a JSON parse for revision history and remediation categories; a pre-parsed revision_history and remediation block in the scope's pages entry would save that call.
verify_close wants unquoted flow keys in the claims file; the format line in the definition is the only place that says so.
