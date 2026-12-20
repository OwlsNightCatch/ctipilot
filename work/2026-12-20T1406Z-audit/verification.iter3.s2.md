**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T17:44:46Z · ended_at=2026-12-20T17:52:36Z · duration_seconds=470

## Verification report: 2026-12-20T1406Z-audit (iter3.s2, role post-fix)

### Deltas

- 9 (F11 Dystopia): record summary now names Europol's 13-country list against Eurojust's 12 and no longer narrates; the section's only content is still the count, residual advisory F11 raised (8c1aed9779).
- 12-16 (F5 N-able CVE rows): confirmed fixed, the twelve CNA records EUVD-2026-126961 to -126972 are in sources[] and carry the XXE file read and outbound requests, loopback and internal addresses, update-metadata file write, repository XXE and ServerUI/ServerUI2 text; one nuance on authentication wording logged as low-confidence F3 (074c03e14d).
- 18 (F9 N-able Exposure): confirmed fixed, Exposure and Defender takeaway now restate 2026.4.2 and 2026.4.2.8 against the N-able blog and release notes.
- 19 (F9 N-able title): confirmed fixed, title reads 'N-able says 2026.4.2 completes the November 9 fixes', the blog's own words.
- 25 (F3 DGFiP ZATAZ): confirmed fixed, the six organisations are named by the prosecutor as ZATAZ reports, among victims of attacks attributed to the group.
- 50 (F5 Vates EUVD citation): confirmed fixed, the CVE-record sentence of the correction cites EUVD-2026-133254.
- 51 (F5 Vates GHSA citation): confirmed fixed, the GHSA sentence cites the advisory; fresh read shows no exploitation statement in it.
- 55 (F16 Vates priority): confirmed, priority high; KEV added 2026-11-25 read via cisa-kev, pre-auth, exploited per Vates; critical not asserted because wide deployment is not shown.

### F3 Citation does not support the claim

#2 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 074c03e14d · "N-able's CNA records for twelve of these ids, CVE-2026-129276 to CVE-2026-129287, describe each flaw and state whether it needs authentication"
  (low confidence) EUVD-2026-126971 (CVE-2026-129286) reads "An attacker able to supply or modify the update metadata received by the server can write files outside the download directory and execute code" and EUVD-2026-126972 (CVE-2026-129287) "An attacker able to supply or modify the repository files received by the server can read files": neither description states whether authentication is needed (only the record's vector carries PR:N), and CVE-2026-129280 says "in some cases without authentication". Narrow to "describe each flaw, and most state the authentication it needs", or name the two exceptions.
  class: scope

#3 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 433e1ec6b0 · "tells customers to upgrade their servers to it as soon as possible, after first upgrading to 2026.4 Hotfix 5 (build 2026.4.1.57); hosted and on-premises customers alike must upgrade every Agent and Probe"
  (low confidence) The release notes say "customers running on-premises N-central deployments should upgrade their servers as soon as possible. Hosted N-central servers are upgraded by N-able." The clause drops "on-premises" and then says "hosted and on-premises customers alike" for Agents and Probes, which reads as if hosted customers also upgrade their servers. Say "on-premises customers".
  class: scope

#4 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 4f2d8b115f · "the ANSSI sensor placement is The Hacker News's account"
  (low confidence) ANSSI's own page says "Du fait du placement de ses sondes de détection, de l'absence de marqueurs de compromission réseau pertinents et de règles de détection spécifiques à cette menace, l'ANSSI n'a pas été en mesure de détecter les comportements suspects"; only where the sensors sit (entry and exit points only) and the missing application-log access are The Hacker News's words. The section states this precisely, the record summary is looser: write "the edges-only sensor placement and missing application-log access are The Hacker News's account".
  class: scope

### F11 Editorial / less-is-more flags

#1 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 514c1a45d5 · "N-able's CNA records for twelve of the Hotfix 3 ids are now cited for each flaw's description and authentication requirement."
  The record summary's second sentence narrates the editorial change ("are now cited") instead of stating a reader-facing fact (check 10d: narrating the edit itself is F11). The 2026-12-20 section carries only the 2026.4.2 delta, so the sentence also states more than the section. Cut it; the sources[] and cves[] changes are declared through fields.
  class: revision

#5 · 2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania · claim 8c1aed9779 · "Europol's own release of 2026-12-14 lists 13 participating countries, Singapore among them, where Eurojust counts 12"
  The reader-facing improvement section and record still consist only of a 12-versus-13 participant count (Europol's prose names 12 countries and its Countries list adds Singapore), which changes nothing a defender does (check 10h: should be internal or nothing); the iteration-2 fix restated the summary but kept the section. Advisory only.
  class: count

### Verdict

CLEAN

Coverage: no missed angle found (whole-run checks 19 and 20 belong to shard s1)
Claims: 59 in scope, 59 with a verdict row (F3 3, ok 56)

### Findings summary (machine-readable)

```yaml
- code: "F11"
  category: "editorial-advisory"
  class: "revision"
  entry: "2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline"
  claim_id: "514c1a45d5"
  url_or_quote: "N-able's CNA records for twelve of the Hotfix 3 ids are now cited for each flaw's description and authentication requirement."
  summary: "The record summary's second sentence narrates the editorial change (\"are now cited\") instead of stating a reader-facing fact (check 10d: narrating the edit itself is F11). The 2026-12-20 section carries only the 2026.4.2 delta, so the sentence also states more than the section. Cut it; the sources[] and cves[] changes are declared through fields."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline"
  claim_id: "074c03e14d"
  url_or_quote: "N-able's CNA records for twelve of these ids, CVE-2026-129276 to CVE-2026-129287, describe each flaw and state whether it needs authentication"
  summary: "(low confidence) EUVD-2026-126971 (CVE-2026-129286) reads \"An attacker able to supply or modify the update metadata received by the server can write files outside the download directory and execute code\" and EUVD-2026-126972 (CVE-2026-129287) \"An attacker able to supply or modify the repository files received by the server can read files\": neither description states whether authentication is needed (only the record's vector carries PR:N), and CVE-2026-129280 says \"in some cases without authentication\". Narrow to \"describe each flaw, and most state the authentication it needs\", or name the two exceptions."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline"
  claim_id: "433e1ec6b0"
  url_or_quote: "tells customers to upgrade their servers to it as soon as possible, after first upgrading to 2026.4 Hotfix 5 (build 2026.4.1.57); hosted and on-premises customers alike must upgrade every Agent and Probe"
  summary: "(low confidence) The release notes say \"customers running on-premises N-central deployments should upgrade their servers as soon as possible. Hosted N-central servers are upgraded by N-able.\" The clause drops \"on-premises\" and then says \"hosted and on-premises customers alike\" for Agents and Probes, which reads as if hosted customers also upgrade their servers. Say \"on-premises customers\"."
- code: "F3"
  category: "claim-not-supported"
  class: "scope"
  entry: "2026-08-15/france-dgfip-tax-authority-credential-intrusion"
  claim_id: "4f2d8b115f"
  url_or_quote: "the ANSSI sensor placement is The Hacker News's account"
  summary: "(low confidence) ANSSI's own page says \"Du fait du placement de ses sondes de détection, de l'absence de marqueurs de compromission réseau pertinents et de règles de détection spécifiques à cette menace, l'ANSSI n'a pas été en mesure de détecter les comportements suspects\"; only where the sensors sit (entry and exit points only) and the missing application-log access are The Hacker News's words. The section states this precisely, the record summary is looser: write \"the edges-only sensor placement and missing application-log access are The Hacker News's account\"."
- code: "F11"
  category: "editorial-advisory"
  class: "count"
  entry: "2026-12-15/operation-dystopia-akira-takedown-arrest-in-romania"
  claim_id: "8c1aed9779"
  url_or_quote: "Europol's own release of 2026-12-14 lists 13 participating countries, Singapore among them, where Eurojust counts 12"
  summary: "The reader-facing improvement section and record still consist only of a 12-versus-13 participant count (Europol's prose names 12 countries and its Countries list adds Singapore), which changes nothing a defender does (check 10h: should be internal or nothing); the iteration-2 fix restated the summary but kept the section. Advisory only."
```

## Retro

The scope's passages for EUVD API rows are JSON windows cut mid-sentence; parsing the cached body as JSON (description, vector, product_version) answered twelve rows in one call.
The cached ANSSI body was a navigation shell in the grep view but the extract held the text; a fresh extract settled it in one call.
None further.
