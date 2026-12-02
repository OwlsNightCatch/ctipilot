**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T21:27:49Z · ended_at=2026-12-02T21:34:17Z · duration_seconds=388

## Verification report: 2026-12-02T2049Z-intel (iter2.s1, role post-fix)

Shard s1 holds one entry, `2026-08-06/veeam-service-provider-console-veeam-one-ten-cves` (updated this run), and 33 claims. Every claim has a verdict row. Pages read fresh in this pass: kb4892 and kb4893 (raw HTML, per-CVE rows), the Bishop Fox post (extract, datePublished 2026-08-26), the CCCS advisory (Date August 4, 2026, Updated December 2, 2026, Update 1), CERT-FR CERTFR-2026-AVI-0968, NCSC-NL NCSC-2026-0276 (CSAF).

### Deltas

- 1. F4 eleventh CVE: confirmed fixed. kb4892 (Published 2026-08-04, Last Modified 2026-08-25) lists seven CVEs including CVE-2026-64632 (8.5); title, headline, summary, body and cves[] say eleven.
- 2. F3 per-CVE affected and fixed builds: confirmed fixed. CVE-2026-58074, -64631, -64632 carry 12.3.0.4670 and 12.3.0.7165, the other four Veeam ONE rows carry 13.1.0.7034 and 13.0.2.7159, as the raw kb4892 rows print them.
- 3. F14 'Every' in the sourcing_note: confirmed fixed.
- 4. F3 impersonation log sequence: confirmed fixed. The section ties the validation failure, channel replacement and certificate issuance to 'an unpatched console' and gives the 9.3.0 write guards separately, as Bishop Fox's two sections do.
- 7. F9 chain versus post-auth: partly fixed. The takeaway now cites the chain, but the sentence it sits in carries a count problem (finding #6) and the 'one meaningful brake' sentence is in scope (finding #7).
- 8. F9 CCCS range: confirmed fixed. The sourcing_note says the CCCS Veeam ONE range ends at 13.1.0.7034, which Veeam lists as fixed (CCCS: 'ONE - Prior to or equal to 13.1.0.7034').
- 9. F8 chain and backport: confirmed fixed, both carried by Bishop Fox ('proved end to end against Veeam's own binaries', 'no 9.2.x backport').
- 11. F5 uncited Veeam ONE role and pre-encryption sentences: confirmed fixed; the console description is cited to Bishop Fox's TL;DR.
- 12. F3 certificate-persistence hedge: confirmed fixed ('read from the code and did not reproduce in the lab').
- 13. F16 priority: declined by the main agent; restated as advisory finding #8.
- 14. F11 credibility wording, em dashes, as-of date: confirmed fixed (only the section heading dash remains; the summary reads 'As of 2026-12-02').
- 5, 6, 10 (Cisco and Arista labels and revisions) belong to shard s2 and were not read here.

### F5: Claims missing inline citation

#1 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: sourcing_note 'Veeam is the CNA and sole assessor here.'
(low confidence) None of the six cited pages states that Veeam is the CVE Numbering Authority for these ids, and the cve.org partner page did not render in this pass. Pre-existing wording: drop 'the CNA' (keep 'sole assessor') or cite the CNA listing.

### F8: Needs more research

#2 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: body ends '**Defender takeaway:** ... In telemetry, watch these hosts for the service process spawning command interpreters or writing outside its application directories, and for agent-identity authentication from addresses that are not the managed host.'
The entry carries no `**Exposure:**` or `**Detection:**` line, although Bishop Fox now clearly supports both. Exposure: agent channel TCP/9999 usually internal, Cloud Connect gateway TCP/6180 internet-facing by design, the three preconditions, the safe patch-state probe. Detection: the AgentAuthorization.log and Agent_Communication.log sequence on unpatched consoles, the 'Saving file' path hunt, the two 9.3.0 guard lines, and the post-patch check because patching does not revoke an issued certificate. That material sits unlabelled in the changelog section, and the main-analysis takeaway still carries a generic telemetry sentence no cited page states and omits the post-patch compromise check. Move the exposure and detection findings into labelled lines in the main analysis (258 of 275 entries in the store's recent months carry **Detection:**) and let the takeaway name the certificate-persistence decision.

### F9: Surface contradiction

#3 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: 'Veeam's two security bulletins of 2026-08-04'
(low confidence) CERT-FR's Documentation list reads 'Bulletin de securite Veeam kb4892 du 29 juillet 2026' while kb4892 prints 'Published: 2026-08-04' (Last Modified 2026-08-25). The entry follows Veeam's page and does not note CERT-FR's different date for the Veeam ONE bulletin; at most one clause in the sourcing_note.

### F11: Editorial / less-is-more flags

#4 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: cves[] CVE-2026-58073 and CVE-2026-58072 `status: [patch-available]`
(low confidence) Headline, summary and evidence now say CCCS reports exploitation in the wild, but the two CVE records keep status [patch-available], so a reader filtering on status sees none. CCCS's wording is 'are being exploited in the wild'. Either add `exploited` to both (the prose already attributes it to CCCS) or leave it off deliberately because the claim is single-source. A deliberate omission is defensible; this is a consistency check.

#5 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: 'Veeam's two security bulletins of 2026-08-04 now list eleven vulnerabilities'
Three small wording items. (1) 'now list' is a relative-time word; 'as of 2026-08-25 (kb4892's last modification)' is absolute. (2) Update section: 'It puts the agent channel on TCP/9999' has no clear antecedent after 'Bishop Fox shows that ... no 9.2.x backport'; 'The agent channel runs on TCP/9999' reads cleanly. (3) sourcing_note: 'so the entry follows Veeam for versions' is a self-reference to the entry; 'Veeam's builds are used for versions' keeps the provenance without it.

### F14: Quantifier without source

#6 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: takeaway 'the two flaws that need no credentials (CVE-2026-64633 and CVE-2026-58073) decide your risk'
Five flaws need no credentials, not two. kb4892 describes CVE-2026-58075 as 'allowing an unauthenticated attacker to read arbitrary files from the host' (vector PR:N). kb4893 describes CVE-2026-58067 ('an unauthenticated attacker to exhaust host memory') and CVE-2026-58071 ('an unauthenticated attacker to access the proxied appliance API as Portal Administrator'). The entry's own cves[] marks 58075, 58067 and 58071 `auth: pre-auth`, and its first paragraph calls 58075 'an unauthenticated arbitrary file read'. The next sentence ('The other post-authentication and administrator-context flaws ...') leaves the three unauthenticated ones unaddressed. Reword to 'the two unauthenticated flaws that give code execution or credential theft' and say where the other three sit.

#7 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: 'the vendor's own vector records high attack complexity, which is the one meaningful brake on the four'
kb4893 puts AC:H on CVE-2026-58073 only, and the same four vectors carry other limiters: CVE-2026-58072 is AT:P/PR:L and CVE-2026-58071 is AT:P. Bishop Fox, cited elsewhere in the entry, has a Preconditions section ('A vulnerable version is necessary but not sufficient, and some of these cut against the worst case') with three conditions: a TCP path to the agent port 9999, 'An agent must be currently logged in', 'The attacker must know a connected agent's GUID' (analysis, not exercised by Bishop Fox). 'The one meaningful brake on the four' is not carried by the cited page. Say that 58073's vector records high attack complexity and drop 'the one meaningful brake', or cite the preconditions.

### F16: Org-triage or priority miscalibration

#8 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves: `priority: notable`
(low confidence) Repeat of an iteration 1 finding the main agent declined with a reason; advisory only. The entry now reports a national authority's in-the-wild exploitation claim for two flaws that Bishop Fox chains into unauthenticated RCE on the console (proved end to end, public detection tool, no 9.2.x backport): a decision beyond the regular patch cycle for any Swiss MSP or public-sector supplier running Service Provider Console. The Phase 4 `high` test asks for plausible exposure, not evidenced Swiss deployment. Keep notable if the single unsourced CCCS claim is judged doubt, but 'no Swiss deployment is evidenced' does not answer a plausible-exposure test.

### Whole-run checks

Update contract (check 10): `updated_at` 2026-12-02T21:12:25Z equals the record's `at`, the `## Update — 2026-12-02T21:12:25Z` section matches, the record's `fields` cover every changed field (the removal of the retired `update_of: null` is named in the run record), the section is the same finding (CCCS exploitation revision of the entry's own CVEs, Bishop Fox analysis of the same two CVEs, the Veeam ONE bulletin's eleventh CVE), and the record summary states what the section states. Dedup: `coverage_lookup.py check` maps every CVE of the entry to this entry only, no duplicate or mis-routed record. Run-record notes about this entry (CCCS Update 1, no source named, KB4893 prints no exploitation statement, priority held at notable) hold against the pages. Missed angle: no missed angle found for this entry's coverage (a second Veeam item in the window is the nginx2root entry's Veeam appliance row, already covered there).

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 5)

No missed angle found.

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: eebe4209b0
  url_or_quote: "the two flaws that need no credentials (CVE-2026-64633 and CVE-2026-58073) decide your risk"
  summary: "Five flaws need no credentials, not two: kb4892 describes CVE-2026-58075 as 'allowing an unauthenticated attacker to read arbitrary files from the host' (vector PR:N), kb4893 describes CVE-2026-58067 ('an unauthenticated attacker to exhaust host memory') and CVE-2026-58071 ('an unauthenticated attacker to access the proxied appliance API as Portal Administrator'), and the entry's own cves[] marks 58075, 58067 and 58071 auth: pre-auth and its first paragraph calls 58075 'an unauthenticated arbitrary file read'. The next sentence ('The other post-authentication and administrator-context flaws ...') leaves the three unauthenticated ones unaddressed. Reword to the two unauthenticated flaws with code-execution or credential-theft impact, and say where the other three sit."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: 880dbe93b8
  url_or_quote: "the vendor's own vector records high attack complexity, which is the one meaningful brake on the four"
  summary: "kb4893 puts AC:H on CVE-2026-58073 only, and the same four vectors carry other limiters: CVE-2026-58072 is AT:P/PR:L and CVE-2026-58071 is AT:P. Bishop Fox, which the entry cites elsewhere, has a Preconditions section ('A vulnerable version is necessary but not sufficient, and some of these cut against the worst case') with three conditions: a TCP path to the agent port 9999, 'An agent must be currently logged in', and 'The attacker must know a connected agent's GUID' (analysis, not exercised by Bishop Fox). 'The one meaningful brake on the four' is therefore not carried by the cited page. Say that 58073's vector records high attack complexity and drop 'the one meaningful brake', or cite the preconditions."
- code: F8
  category: needs-more-research
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  url_or_quote: "body ends: '**Defender takeaway:** ... In telemetry, watch these hosts for the service process spawning command interpreters or writing outside its application directories, and for agent-identity authentication from addresses that are not the managed host.'"
  summary: "The entry carries no `**Exposure:**` or `**Detection:**` line, although Bishop Fox now clearly supports both: exposure (agent channel TCP/9999 usually internal, Cloud Connect gateway TCP/6180 internet-facing by design, the three preconditions, the safe patch-state probe) and detection (the AgentAuthorization.log and Agent_Communication.log sequence on unpatched consoles, the 'Saving file' path hunt, the two 9.3.0 guard lines, and the post-patch check because patching does not revoke an issued certificate). That material sits unlabelled in the changelog section, and the main-analysis takeaway still carries a generic telemetry sentence no cited page states and omits the post-patch compromise check. Move the exposure and detection findings into labelled lines in the main analysis (store convention: 258 of 275 recent entries carry **Detection:**) and let the takeaway name the certificate-persistence decision."
- code: F16
  category: org-triage
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  url_or_quote: "priority: notable"
  summary: "(low confidence) Repeat of an iteration 1 finding the main agent declined with a reason; advisory only. The entry now reports a national authority's in-the-wild exploitation claim for two flaws that Bishop Fox chains into unauthenticated RCE on the console (proved end to end, public detection tool, no 9.2.x backport), which is a decision beyond the regular patch cycle for any Swiss MSP or public-sector supplier running Service Provider Console; the Phase 4 `high` test asks for plausible exposure, not evidenced Swiss deployment. Keep notable if the single unsourced CCCS claim is judged doubt, but the 'no Swiss deployment is evidenced' ground does not apply to a plausible-exposure test."
- code: F11
  category: editorial-advisory
  class: exploitation
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  url_or_quote: "cves: CVE-2026-58073 and CVE-2026-58072 status: [patch-available]"
  summary: "(low confidence) The record moves headline, summary and evidence to 'CCCS says exploited in the wild' but the two CVE records keep status [patch-available], so a reader filtering on status sees no exploitation. CCCS's own wording is 'are being exploited in the wild'; either add `exploited` to both records (attributed to CCCS in the prose, already the case) or keep it off deliberately because the claim is single-source and say so. A deliberate omission is defensible, this is a consistency check."
- code: F9
  category: surface-contradiction
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  url_or_quote: "Veeam's two security bulletins of 2026-08-04"
  summary: "(low confidence) CERT-FR's Documentation list reads 'Bulletin de securite Veeam kb4892 du 29 juillet 2026' while kb4892 prints 'Published: 2026-08-04' (Last Modified 2026-08-25). The entry follows Veeam's own page and does not note CERT-FR's different date for the Veeam ONE bulletin; at most one clause in the sourcing_note."
- code: F5
  category: missing-citation
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  claim_id: a305667661
  url_or_quote: "Veeam is the CNA and sole assessor here."
  summary: "(low confidence) None of the six cited pages (kb4892, kb4893, CERT-FR, NCSC-NL, CCCS, Bishop Fox) states that Veeam is the CVE Numbering Authority for these ids, and the cve.org partner page did not render in this pass. Pre-existing wording; either drop 'the CNA' (keep 'sole assessor') or cite the CNA listing."
- code: F11
  category: editorial-advisory
  entry: 2026-08-06/veeam-service-provider-console-veeam-one-ten-cves
  url_or_quote: "Veeam's two security bulletins of 2026-08-04 now list eleven vulnerabilities"
  summary: "Three small wording items. (1) 'now list' is a relative-time word; 'as of 2026-08-25 (kb4892's last modification)' is absolute. (2) Update section: 'It puts the agent channel on TCP/9999' has no clear antecedent after 'Bishop Fox shows that ... no 9.2.x backport'; 'The console puts ...' or 'The agent channel runs on TCP/9999' reads cleanly. (3) sourcing_note: 'so the entry follows Veeam for versions' is a self-reference to the entry; 'Veeam's builds are used for versions' keeps the provenance without it."
```

## Retro

- The text extract of kb4892 drops the per-CVE fixed-build lists, so the raw page (302 KB, `url` with a raised `--max-chars`) had to be fetched and stripped by hand; a `kb-table` mode in `fetch_source.py` that prints CVE heading, vector and Solution lines would save a pass.
- The scope's pre-located passages for the Bishop Fox rows were often the wrong paragraph (the detection-tool row pointed at a code listing); reading the whole 27 KB extract once was cheaper than following them.
- Change: none beyond the above.
