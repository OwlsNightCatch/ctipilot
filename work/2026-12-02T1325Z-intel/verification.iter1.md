**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T13:52:21Z · ended_at=2026-12-02T14:00:24Z · duration_seconds=483

## Verification report: 2026-12-02T1325Z-intel (iter1, role first)

All 36 claims in scope have a verdict row in `verification.iter1.claims.yaml`. Pages read fresh: Onapsis (extract and raw HTML), Accenture APEX Labs (extract, raw HTML, GitHub commit history), SAP Patch Day bulletin 2025 (cached extract, November section), ENISA EUVD record (API JSON), CISA alert (extract).

### F3 Citation does not support the claim

**#1 (date) 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev.** Every `[Onapsis, 2026-12-01]` and `sources[3].date: "2026-12-01"`. The page's own JSON-LD reads `datePublished 2026-11-25T17:35:32+00:00` (`dateModified` and `article:modified_time` 2026-12-01T17:38:22), and its Timeline table says `2026-11-25 | Release of this article to the general public`. 2026-12-01 is the revision stamp, six days after publication. Use 2026-11-25 in all citations and the source record; the run record note "page dated 2026-12-01" repeats the same slip. Rows: 3cc3c8c72b, f480310745, 9c4cecd435, 1b5dacdb25, 41d9635fb6, 259cd20c76, 627aedc7de, 668128cd64, 2ee09a7808, 352f927aac, f75702dd26. The update is still a genuine delta (the page post-dates the entry's 2026-11-21 creation).

**#2 (modality) same entry, title and headline.** "one unauthenticated request gives RCE, exploited" and "reaches code execution, exploited". Onapsis: the flaw "can be escalated to remote code execution (RCE) under specific circumstances"; the 10.0 vs 6.5 gap "mainly reflects which gadgets are assumed to be available at runtime. That depends on the libraries present on the system and on any deserialization filtering"; Note 3660659 "blocks ... the RCE sink used in the proof of concept". Exploitation section: attempts only, "Only one request was well-formed and reached the vulnerable code path". The title and headline state RCE unconditionally beside "exploited". Restore the bound (Onapsis demonstrated RCE; depends on gadget availability and deserialization filtering) and say attempts. Rows: 6be92b5d47, 80487c3789.

**#3 (low confidence, date) same entry, actions[1].** "reachable and unpatched since early November" vs Onapsis "reachable and unpatched during CW45" and the entry's own Detection line "during calendar week 45". Read as continuous, "since early November" drops portals exposed in CW45 (2 to 8 November) and patched later. Use the page's wording. Row: 36d78dca54.

**#4 (low confidence, date) 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial.** Every `[Accenture APEX Labs, 2026-12-02]`, `sources[0].date`, `event_date`. The page prints only "Published December 2026" (`<time datetime="2026-12">`); 2026-12-02 is the extractor's file date. GitHub history shows `artex-intrusion/index.html` added in commit 2026-12-01T21:15:32Z (merged 21:16:51Z). One day off, so advisory; cite 2026-12-01 or the month.

### F4 Unsupported / hallucinated facts

**#5 Accenture, summary.** "publishes sequence and velocity detections rather than indicators". The page has an "Indicators and detection content" section with a network-indicator table (IPs, a domain), bulk-import lists, user agents and file artifacts; it says sequence and velocity are "likely to be more effective than relying on static indicators". The entry's own sourcing_note says "The report also publishes network indicators and detection rules". Reword to "favors ... over static indicators". Row: 4ce1793f17.

**#6 Accenture, Exposure and sourcing_note.** "the report names no product or CVE" and "no identity or cloud product is named". The report names Azure storage ("request a SAS token ... to Azure storage"; the entry's body itself says "SAS tokens for Azure storage"), the Azure Monitor tables StorageBlobLogs and ApiManagementGatewayLogs, and, in the indicator table, "Scanning, Auth0 testing, Nuclei". It names no vulnerable product or CVE. Reword to "names no vulnerable product or CVE"; consider `affected_products` for the abused Azure services. Rows: 018e4fc92f, c33abba9e7.

### F8 Needs more research

**#7 SAP entry, Detection.** Onapsis lists a third telemetry class the entry drops: "Also look for new files in web-accessible directories, for example under .../j2ee/cluster/apps/...". The entry says to check for web shells but omits the file-system check that finds them.

**#8 Accenture, Detection.** The page lists six detection classes; the entry carries three. Dropped, and mapped to behavior the body describes: converter and document-service probing ("Alert on file://, UNC, and internal addresses in URL parameters, and on server-side converters that make outbound requests") and volume and egress ("Alert on anomalous download volume per identity and key", for the 8.6 GB exfiltration).

### F11 Editorial / less-is-more flags

**#9 SAP, update record summary.** "The entry now carries that mechanism, the detection pointers, the second SAP note and the compromise check, and moves to high." The Update section carries no detection pointers and says nothing on priority, and the sentence is record-keeping narration in a reader-facing field. State only what the section states.

**#10 (low confidence) Accenture, techniques[].** Ids are behavior-supported. Missing: attacker-enrolled TOTP factor is T1098.005 Device Registration ("register a device to an adversary-controlled account ... in a multifactor authentication (MFA) system"); T1556.006 ("disable or modify MFA mechanisms") is the looser fit. "Stored documents were modified, 13 of them within 19 seconds" is T1565.001, unmapped. No id claims web-shell execution (good).

**#11 Accenture, relevance ground.** A single-source US financial incident with no Swiss nexus should say which ground earns it (check 12); the body never does (the run record does). One clause on the transferable reset-to-MFA-enrolment chain would do; consider adding `2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland` to `references[]`.

### F13 Analytical link as fact

**#12 SAP, sourcing_note.** "two independent exploitation signals". No cited page states independence: CISA says only "based on evidence of active exploitation" with no basis; Onapsis says "Subsequently, other reports of active exploitation have surfaced" before "CISA added CVE-2025-42884 ... on November 20, 2026" and does not say whether CISA relied on it; ENISA carries only `exploitedSince 2026-11-20`. Drop "independent". Row: 1927d89ece.

### F18 Action-item discipline

**#13 SAP, actions[1].** "search proxy and access logs for POSTs to /DefaultService_PcmSi/ that carry JNDI factory or provider-URL properties, outbound connections from the AS Java server to Internet hosts, and shells or download tools running as the <sid>adm user" restates the body's Detection line clause for clause (17b). Keep actions[0], drop actions[1].

### Checked and held

- ARTEX attribution stays APEX's moderate-confidence assessment in body, summary and sourcing_note; no ARTEX-specific markers and "could not establish when the operator began using the framework" are carried. Timing figures (about five minutes, about 0.9 seconds, 13 documents in 19 seconds, about 8.6 GB across about 8,000 files) match the page. No sentence says the uploaded files were executed as web shells.
- SAP: Note 3660969 on 2025-11-11, CVSS 6.5 (SAP bulletin November 2025 row: EP-BASIS 7.50, EP-RUNTIME 7.50, Medium, 6.5; ENISA baseScoreVersion 3.1), Onapsis 10.0 with vector, Note 3660659, CW45 first attempts, KEV 2026-11-20. Record `fields` cover every changed frontmatter line in the diff; `updated_at` equals the record's `at`. ENISA citation date 2026-11-20 left alone (living record: datePublished 2025-11-11, dateUpdated 2026-11-21, exploitedSince 2026-11-20).
- Registry additions (tool:scopeweaver variant-of tool:artex; the incident key) say only what APEX states. All seven `references[]` paths exist; no CVE overlap or duplicate of a stored finding.
- Priority high on the SAP update and notable on the Accenture entry are defensible; classification B/2 on both fits the sources (Accenture single-source, Onapsis vendor research with CISA and ENISA corroborating exploitation).

### Verdict

NEEDS_FIXES (truth: 5, editorial: 3, advisory: 5)

Coverage: no missed angle found (KEV newest dateAdded 2026-11-30, none in the window; targeted searches for in-window exploited flaws and for further CVE-2025-42884 reporting surfaced nothing the run missed).

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev
  claim_id: 3cc3c8c72b
  url_or_quote: "([Onapsis, 2026-12-01](https://onapsis.com/blog/cve-2025-42884-sap-netweaver-jndi-injection-rce/)) and sources[].date: \"2026-12-01\""
  summary: "The Onapsis page's own JSON-LD says datePublished 2026-11-25T17:35:32+00:00 (dateModified and article:modified_time 2026-12-01T17:38:22+00:00) and its Timeline table reads '2026-11-25 | Release of this article to the general public'. 2026-12-01 is the modification stamp the extractor reported, 6 days after publication. Every '[Onapsis, 2026-12-01]' citation (body, Exposure, Detection, Defender takeaway, Update section) and sources[3].date carry the wrong date; use 2026-11-25. Rows affected: 3cc3c8c72b, f480310745, 9c4cecd435, 1b5dacdb25, 41d9635fb6, 259cd20c76, 627aedc7de, 668128cd64, 2ee09a7808, 352f927aac, f75702dd26. The run record note 'page dated 2026-12-01' misstates this too (2026-12-01 is the revision date)."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev
  claim_id: 80487c3789
  url_or_quote: "headline: \"SAP Portal CVE-2025-42884: one unauthenticated request gives RCE, exploited\"; title: \"unauthenticated JNDI injection reaches code execution, exploited\""
  summary: "Onapsis's key points say the flaw 'can be escalated to remote code execution (RCE) under specific circumstances', and its scoring section says the 10.0 vs 6.5 gap 'mainly reflects which gadgets are assumed to be available at runtime. That depends on the libraries present on the system and on any deserialization filtering' (Note 3660659 'blocks ... the RCE sink used in the proof of concept'). Its exploitation section reports attempts only ('Only one request was well-formed and reached the vulnerable code path'), no successful code execution. Title and headline state RCE unconditionally beside 'exploited', which reads as RCE exploited in the wild. Restore the bound (Onapsis demonstrated RCE, conditional on gadget availability and deserialization filtering) and say attempts observed."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev
  claim_id: 36d78dca54
  url_or_quote: "actions[1]: \"For portals that were reachable and unpatched since early November, search proxy and access logs ...\""
  summary: "(low confidence) Onapsis's compromise-assessment step reads 'check systems that were reachable and unpatched during CW45', and the entry's own Detection line says 'during calendar week 45'. 'Since early November' (read as continuously unpatched) would exclude portals exposed in CW45 (2026-11-02 to 11-08) and patched afterwards. Use the page's population wording."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial
  url_or_quote: "([Accenture APEX Labs, 2026-12-02](https://accenture.github.io/cyber-intelligence/artex-intrusion/)); sources[0].date and event_date \"2026-12-02\""
  summary: "(low confidence) The page prints only 'Published December 2026' (<time datetime=\"2026-12\">); 2026-12-02 is the extractor's file date, not a dateline. The GitHub repo history shows artex-intrusion/index.html added in commit 2026-12-01T21:15:32Z (merged 21:16:51Z), so 2026-12-01 is the likelier publication day. One day off, so advisory; consider citing the month-level date the page gives or 2026-12-01."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial
  claim_id: 4ce1793f17
  url_or_quote: "summary: \"... publishes sequence and velocity detections rather than indicators.\""
  summary: "The cited page has an 'Indicators and detection content' section with a network-indicator table (IP addresses and a domain), plain bulk-import lists, user agents and file artifacts, besides the detection logic; its own text says sequence and velocity detections are 'likely to be more effective than relying on static indicators'. The entry's sourcing_note also says 'The report also publishes network indicators and detection rules', so the summary contradicts the body. Reword to 'favors sequence and velocity detections over static indicators'."
- code: F4
  category: hallucinated-fact
  class: scope
  entry: 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial
  claim_id: 018e4fc92f
  url_or_quote: "Exposure: \"... the report names no product or CVE\"; sourcing_note: \"no identity or cloud product is named\""
  summary: "The report names Azure storage ('request a SAS token ... to Azure storage'; the entry's own body says 'SAS tokens for Azure storage'), Azure Monitor tables (StorageBlobLogs, ApiManagementGatewayLogs) and, in the indicator table, 'Scanning, Auth0 testing, Nuclei'. It names no vulnerable product or CVE. Reword to 'names no vulnerable product or CVE' and drop 'no identity or cloud product is named'; consider affected_products for the abused Azure services. Also contradicts the body in the same entry (check 6)."
- code: F8
  category: needs-more-research
  entry: 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev
  url_or_quote: "Detection: ... Patching does not remove web shells, implants or credentials already taken"
  summary: "The Onapsis Detection list has a third telemetry class the entry drops: 'Also look for new files in web-accessible directories, for example under .../j2ee/cluster/apps/...' (server file-system check). The entry tells readers to check for web shells but omits the file-system telemetry that finds them. Add it to the Detection line."
- code: F8
  category: needs-more-research
  entry: 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial
  url_or_quote: "Detection: authentication logs ...; API Management gateway logs ...; storage logs ..."
  summary: "The page's detection list has six classes; the entry carries three and drops two that map to behavior the body describes: converter and document-service probing ('Alert on file://, UNC, and internal addresses in URL parameters, and on server-side converters that make outbound requests') and volume and egress ('Alert on anomalous download volume per identity and key', for the 8.6 GB exfiltration). Add them to the Detection line."
- code: F11
  category: editorial-advisory
  entry: 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev
  url_or_quote: "updates[0].summary: \"The entry now carries that mechanism, the detection pointers, the second SAP note and the compromise check, and moves to high.\""
  summary: "The record summary says more than the Update section: the section carries no detection pointers and nothing about priority, and 'The entry now carries ... and moves to high' is record-keeping narration in a reader-facing field (check 10d and 18). State only what the section states (mechanism, CVSS 10.0 vs 6.5, first exploitation attempts in CW45, Notes 3660969 and 3660659, compromise check)."
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial
  url_or_quote: "techniques: [T1595.002, T1595.003, T1110.003, T1556.006, T1136.003, T1078.004, T1530]"
  summary: "(low confidence) Ids are supported by described behavior (Nuclei scan, path guessing, password-grant sweep, new accounts via self-registration, administrator sign-in, bulk storage egress). The attacker-enrolled TOTP factor is ATT&CK's T1098.005 Device Registration ('register a device to an adversary-controlled account ... in a multifactor authentication system'), which is missing, and T1556.006 ('disable or modify MFA mechanisms') is the looser fit. The page's 'Stored documents were modified, 13 of them within 19 seconds' is T1565.001 Stored Data Manipulation, also unmapped."
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/accenture-apex-labs-an-intrusion-at-a-us-financial
  url_or_quote: "body opening paragraph (no relevance sentence)"
  summary: "A US financial-sector single-source incident with no Swiss nexus should say which ground earns its place (check 12); the entry never does. The run record gives it (store already shows ARTEX-class agentic tooling against Swiss cantonal authorities, entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md; and new observables). One clause pointing at the transferable reset-to-MFA-enrolment chain would do; the entry should also consider listing that BACS entry in references[]."
- code: F13
  category: analytical-link-as-fact
  entry: 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev
  claim_id: 1927d89ece
  url_or_quote: "sourcing_note: \"CISA's listing and Onapsis's own sensor sightings are two independent exploitation signals\""
  summary: "No cited page states independence. The CISA alert says only 'based on evidence of active exploitation' and does not name its basis; the Onapsis page says 'Subsequently, other reports of active exploitation have surfaced' before 'CISA added CVE-2025-42884 ... on November 20, 2026' and does not say whether CISA relied on Onapsis. ENISA's record only carries exploitedSince 2026-11-20. Drop 'independent' (say CISA lists it as exploited without describing the case, and Onapsis reports its own sensor sightings)."
- code: F18
  category: action-item-discipline
  entry: 2026-11-21/sap-netweaver-enterprise-portal-cve-2025-42884-kev
  claim_id: 36d78dca54
  url_or_quote: "actions[1]: \"... search proxy and access logs for POSTs to /DefaultService_PcmSi/ that carry JNDI factory or provider-URL properties, outbound connections from the AS Java server to Internet hosts, and shells or download tools running as the <sid>adm user.\""
  summary: "Restates the body's Detection line almost clause for clause (POSTs to the path with the JNDI properties, outbound connections from the AS Java server, child shells or curl/wget as <sid>adm). Check 17(b). Keep actions[0] (patch both notes, block the path), drop actions[1], or fold the compromise-check scope into one line."
```

## Retro

- The date check cost the most: trafilatura's `date` field reported the modification stamp (Onapsis) and the fetch date (Accenture), so a cited-date check needs the raw HTML JSON-LD and, for GitHub Pages reports, the repo commit history.
- Change: have the scope rows carry the page's JSON-LD `datePublished` (or "none printed") next to each citation date, so the date class is a lookup rather than a second fetch.
