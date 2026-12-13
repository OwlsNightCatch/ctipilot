**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-13T16:59:47Z · ended_at=2026-12-13T17:14:32Z · duration_seconds=885

## Verification report: 2026-12-13T1406Z-audit (iter2.s3, role post-fix)

### Deltas

- 11 (Lazarus CVE-2025-49113 fixed/status): confirmed fixed. fixed is now null; Check Point says exploitation needs valid credentials and the servers ran 'versions vulnerable', KEV listing 2026-02-20 confirmed. Related residual on the Masstraction entry (same pattern), see findings.
- 17 (F5 APM EUVD wording): confirmed fixed. Body, section and record read 'updated 2026-12-10' and 'Exploited since Dec 5, 2024', which the EUVD page prints.
- 25 (ExtendThemes eight plugins citation): confirmed fixed. Kubio closure cited to the WordPress.org listing, 'closed all eight' cited to Wordfence.
- 26 (ExtendThemes takeaway, cached notices): confirmed fixed. The takeaway no longer says delete cached notices; it matches Wordfence's recommendations.
- 27 (ExtendThemes OPE/iConvert verification): confirmed fixed. OPE 1.6.58 is 'package reviewed by Wordfence', iConvert 1.2.2 is 'changelog says'.
- 28 (ExtendThemes exposure window): confirmed fixed. The 5 December 20:25 to 7 December 14:18 UTC window is bound to Kubio and Kubio PRO sites in body, actions[0], summary and section.
- 33 (Magnolia 6.4.12 and the fix): confirmed fixed. 6.4.12 is described as including the 6.4.11-sp1 mail-template change, outside the CVE record's 6.4 range, with sp2 vulnerabilities unnamed on the known-issues page.
- 34 (Java4Shell record typing): partial, accepted as recorded. The earlier 2026-11-29 section is unchanged and the new facts (Splunk 26.7.2, Fortinet seven, Broadcom DCSM, Citrix Scout) all hold against the pages.
- 35 (ExtendThemes record summary omitted Colibri PRO): confirmed fixed. The record summary now carries the untested Colibri PRO 1.0.432-pro report.
- 37 (nginx headline Plus target): confirmed fixed. docs.nginx.com lists PLS.37.3.2.1 CR and PLS.37.0.10.1 LTS (December 09 2026) as security releases with the six CVEs.
- 38 (nginx actions[0] Plus floor): confirmed fixed. actions[0] names 37.3.2.1 or 37.0.10.1.
- 39 (DGFiP infostealer reading): confirmed fixed. Applied to the DGFiP staff passwords only, as The Hacker News's 'first route'.
- 40 (nginx AhnLab hedge): confirmed fixed. 'says success is hard to judge from application logs alone' matches 'difficult to determine whether an attack was successful based on application logs alone'.
- 41 (Danfoss DSA-2026-12-02 label): confirmed fixed. Label 2026-11-20 (publication); the update log reads 30 November Update / 20 November Publication.
- 49 (DGFiP ANSSI and the Education Ministry): confirmed fixed. ANSSI names the ministry only as a third party from which lateral movement occurred.
- 50 (nginx 'state no exploitation'): confirmed fixed. 'The release notes do not mention exploitation' holds on nginx.org CHANGES, CHANGES-1.30 and the docs.nginx.com sections.
- 51 (nginx label 2026-11-23): declined by the main agent; accepted. The prose names both releases' date 2026-12-09, which the pages carry.
- 52 (nginx AhnLab traces): confirmed fixed. Error-log traces for all five, access-log trace for CVE-2026-123007 only, matching AhnLab.
- 53 (Danfoss CERT-FR label): confirmed fixed. Label 2026-10-12 (first version); the closure sentence is read from the 01 December 2026 version row.
- 54 (Danfoss DSA update wording): confirmed fixed. 'updated DSA-2026-12-02 on 2026-11-30, and it now says ...' states only what the page shows.
- 56 (Starlette CVSS 6.5): declined, accepted. The cached raw page carries 'CVSS overall score 6.5', so the score is on the cited page.
- 57 (LiteLLM 'June 2026'): NOT fixed. The rewording to 'LiteLLM's half ... disclosed in June 2026' rests on a wrong premise: the GHSA page (fresh read) was published 2026-04-21. New F3 raised.
- 58 (DGFiP workflow language): confirmed fixed. 'cases covered above' and 'cluster covered above' replace the workflow wording.

### F3 Citation does not support the claim

#1 · 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions · claim b5e95a38f9 · "LiteLLM's half of the chain was disclosed in June 2026 ([BerriAI (GitHub Security Advisory), 2026-06-09](https://github.com/BerriAI/litellm/security/advisories/GHSA-v4p8-mg3p-g94g))"
  The cited GHSA page (read fresh) prints 'Published: 2026-04-21T17:19:18Z · updated 2026-09-15T14:20:40Z' and 'Apr 21, 2026'; no June date appears on it. The 2026-06-09 in the label (and in this sources[] record) is the date of the store's KEV entry, not the advisory's publication. Iteration 1's premise for the 'June 2026' wording was wrong: say LiteLLM's advisory was published in April 2026 (the Starlette half on 2026-05-21, and Horizon3 chained them on 2026-06-01) and label the citation 2026-04-21.
  class: date

### F5 Claims missing inline citation

#2 · 2026-07-09/unk-masstraction-roundcube-edge-exploitation · claim 26d07d3bee · ""fixed": "vendor-patched (2024)""
  (low confidence) The only cited page (Proofpoint, 2026-07-07) calls the flaws 'n-day vulnerabilities' but no sentence says a patch exists or gives a patch year (grep for patch, fixed, upgrade, update to finds nothing). Same pattern iteration 1 fixed on the Lazarus entry (finding 11): set fixed to null or cite a Roundcube release notice that prints the CVE id.
  class: fix

#3 · 2026-07-09/unk-masstraction-roundcube-edge-exploitation · claim ddd199b931 · ""fixed": "vendor-patched (2025)""
  (low confidence) Proofpoint describes only the CVE-2025-49113 deserialization exploit chain; it states neither that a patch exists nor a patch year. Same fix as for CVE-2024-42009: null, or cite a Roundcube notice that prints the CVE id.
  class: fix

### F11 Editorial / less-is-more flags

#4 · 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws · "section 2026-12-13T15:29:53Z names CVE-2026-137663, CVE-2026-141128, CVE-2026-141132, CVE-2026-141133, CVE-2026-141135, CVE-2026-141138; the record's fields are [actions, body, headline, sources, summary] and cves[] holds none of them"
  The six flaws that make 1.31.11 / 1.30.9 / Plus 37.3.2.1 the update target appear only in the section; cves[] carries no rows for them although it carries rows for the entry's other secondary flaws (for example CVE-2026-132779, CVE-2026-120993). A CVE-keyed lookup or reader filter will miss them. Advisory: add cves[] rows (fixed per nginx.org CHANGES) and declare cves in the record's fields, or leave as is.
  class: fix

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 3)

Coverage: no missed angle found
Claims: 95 in scope, 95 with a verdict row (F3 1, F5 2, ok 92)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-08-31/ai-infrastructure-litellm-ragflow-kestra-intrusions
  claim_id: b5e95a38f9
  url_or_quote: "LiteLLM's half of the chain was disclosed in June 2026 ([BerriAI (GitHub Security Advisory), 2026-06-09](https://github.com/BerriAI/litellm/security/advisories/GHSA-v4p8-mg3p-g94g))"
  summary: "The cited GHSA page (read fresh) prints 'Published: 2026-04-21T17:19:18Z · updated 2026-09-15T14:20:40Z' and 'Apr 21, 2026'; no June date appears on it. The 2026-06-09 in the label (and in this sources[] record) is the date of the store's KEV entry, not the advisory's publication. Iteration 1's premise for the 'June 2026' wording was wrong: say LiteLLM's advisory was published in April 2026 (the Starlette half on 2026-05-21, and Horizon3 chained them on 2026-06-01) and label the citation 2026-04-21."
- code: F5
  category: missing-citation
  class: fix
  entry: 2026-07-09/unk-masstraction-roundcube-edge-exploitation
  claim_id: 26d07d3bee
  url_or_quote: "\"fixed\": \"vendor-patched (2024)\""
  summary: "(low confidence) The only cited page (Proofpoint, 2026-07-07) calls the flaws 'n-day vulnerabilities' but no sentence says a patch exists or gives a patch year (grep for patch, fixed, upgrade, update to finds nothing). Same pattern iteration 1 fixed on the Lazarus entry (finding 11): set fixed to null or cite a Roundcube release notice that prints the CVE id."
- code: F5
  category: missing-citation
  class: fix
  entry: 2026-07-09/unk-masstraction-roundcube-edge-exploitation
  claim_id: ddd199b931
  url_or_quote: "\"fixed\": \"vendor-patched (2025)\""
  summary: "(low confidence) Proofpoint describes only the CVE-2025-49113 deserialization exploit chain; it states neither that a patch exists nor a patch year. Same fix as for CVE-2024-42009: null, or cite a Roundcube notice that prints the CVE id."
- code: F11
  category: editorial-advisory
  class: fix
  entry: 2026-11-19/nginx-nginx2root-five-unauth-memory-corruption-flaws
  url_or_quote: "section 2026-12-13T15:29:53Z names CVE-2026-137663, CVE-2026-141128, CVE-2026-141132, CVE-2026-141133, CVE-2026-141135, CVE-2026-141138; the record's fields are [actions, body, headline, sources, summary] and cves[] holds none of them"
  summary: "The six flaws that make 1.31.11 / 1.30.9 / Plus 37.3.2.1 the update target appear only in the section; cves[] carries no rows for them although it carries rows for the entry's other secondary flaws (for example CVE-2026-132779, CVE-2026-120993). A CVE-keyed lookup or reader filter will miss them. Advisory: add cves[] rows (fixed per nginx.org CHANGES) and declare cves in the record's fields, or leave as is."
```

## Retro

Large frontmatter claims (the Danfoss and nginx summaries bundle dozens of clauses, each with one pre-located passage) cost many extra greps; splitting a summary into clause rows in the ledger would let one grep settle one row.
A scope row marked fetch: fresh whose cache body is already the fresh read still needs the header date_published read; a ledger line printing the page's own published and modified dates beside the claim's label date would have flagged the LiteLLM mismatch at once.
none otherwise.
