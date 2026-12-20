**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T17:14:32Z · ended_at=2026-12-20T17:23:58Z · duration_seconds=566

## Verification report: 2026-12-20T1406Z-audit (iter2.s7, role post-fix)

### Deltas

- 26 (CODESYS record summary, version 4.0.0 list): confirmed fixed; SEVD-2026-341-01 revision table gives 3.0.0 (2026-12-09) Easy Modicon M310 and 4.0.0 (2026-12-18) HMISCU, GP-Pro EX, Vijeo Designer, EcoStruxure Operator Terminal Expert, Pro-face BLUE; the affected-products table lists BESS and EMO-M as all versions; summary now states the listed state, section dates M310 to 3.0.0.
- 27 (CODESYS record narration): confirmed removed; the record summary and section state the same facts; kept reader-facing, no new finding.
- 28 (Danfoss length-trim clause): confirmed dropped from the record summary.
- 72 (Lazarus FudModule v3.1 label): confirmed; the raw Check Point page carries an h2 'FudModule v3.1' directly above 'Except for a novel, completely different exploit chain, this FudModule's post-exploitation behavior is quite similar to FudModule v3'.
- 73 (Lazarus record summary false 'not v3.1'): confirmed fixed; the record summary now states only the RelayShell, Enveil and leaked-credential facts, all on the page.
- 75 (Lazarus Correction narration): confirmed fixed; the section states Check Point's facts and names the earlier advice in the past tense after them.
- 80 (Abacus St. Gallen): confirmed fixed; 'eastern Swiss ERP vendor' rests on Netzwoche 'Der Ostschweizer Softwarehersteller Abacus'.
- 81 (Abacus T1486): declined, not re-raised per the brief.
- 82 (Abacus 'and support'): confirmed fixed; the Exposure line now says 'Abacus's sales partners'.

### F3 Citation does not support the claim

#1 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim 630d53c725 · "Midnight Blue reports six pre-authentication code-execution flaws in every AK-SM 800A firmware up to 5.4.0"
  This fire's summary trim removed 'and including': Midnight Blue's page gives 'Affected versions: All up to and including 5.4.0' and adds that 'version 5.4.0 ... still contains the highlighted vulnerabilities'. 'up to 5.4.0' can be read as excluding 5.4.0, the newest release before 5.5.2. Restore 'up to and including 5.4.0' (the body and the 2026-11-29 section already say it).
  class: version

#3 · 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule · claim 34e2b5a5a9 · "Rather than attacker-registered infrastructure, the operators run through compromised Roundcube webmail and content-management servers"
  (low confidence) The sentence predates this fire apart from its hedges. Check Point's TL;DR says the C2 'consists of compromised Roundcube and WordPress servers hosting RelayShell', but its IOC block headed 'SecurityPDF Website & Troy C2' lists envell[.]xyz, enveil[.]online, uxtramine[.]org and two IP addresses, and the Troy backdoor 'supports three Command and Control (C2) servers, each configured with a URL and port'. The contrast with 'attacker-registered infrastructure' (and the Detection-section reasoning 'beats standing up new domains', which Check Point does not state) goes beyond the page; scope it to the RelayShell relay layer.
  class: scope

#4 · 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities · claim 99f19fc10f, 335c081e1b · "whose contact information Abacus says was taken from its mail server"
  (low confidence) The page says 'Zudem wurde unser Mailserver angegriffen. Der Server wurde überwacht, darum sind nur wenige E-Mails abgeflossen. Es sind jedoch Kontaktinformationen von Mitarbeitenden der Abacus und ihrer Vertriebspartner entwendet worden.' It does not say the contact data came from the mail server; the body's own wording ('the mail server had been attacked too ... but contact information ... was taken') is faithful, the Exposure line and summary ('was taken from its mail server') add the location and attribute it to Abacus.
  class: scope

### F11 Editorial / less-is-more flags

#5 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim e865f6ec16 · "Danfoss's AK-SM 800A software page now lists software version 5.5.2"
  The software page is undated and revised in place; 'now lists' (also in the record summary) states a status that can change without the day it was read. Write 'as of 2026-12-20' in the section.
  class: revision

### F13 Analytical link as fact

#2 · 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack · claim 630d53c725 · "later waves reached stores in at least six more countries, including Switzerland, and the French blood service"
  (low confidence) The shortened summary says the later waves reached the French blood service, dropping the earlier 'through a supplier'. The entry's own 2026-11-05 section says EFS reports an incident at a refrigeration-equipment supplier (Coolworld per press) and 'No source names Danfoss, Copeland or Dixell equipment for this case'. Re-add the supplier scope or leave the blood service out of the summary.
  class: attribution

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 4)

Coverage: no missed angle found (shard s7; the whole-run checks 19 and 20 belong to s1)
Claims: 60 in scope, 60 with a verdict row (F3 4, ok 56)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: "630d53c725"
  url_or_quote: "Midnight Blue reports six pre-authentication code-execution flaws in every AK-SM 800A firmware up to 5.4.0"
  summary: "This fire's summary trim removed 'and including': Midnight Blue's page gives 'Affected versions: All up to and including 5.4.0' and adds that 'version 5.4.0 ... still contains the highlighted vulnerabilities'. 'up to 5.4.0' can be read as excluding 5.4.0, the newest release before 5.5.2. Restore 'up to and including 5.4.0' (the body and the 2026-11-29 section already say it)."
- code: F13
  category: analytical-link-as-fact
  class: attribution
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: "630d53c725"
  url_or_quote: "later waves reached stores in at least six more countries, including Switzerland, and the French blood service"
  summary: "(low confidence) The shortened summary says the later waves reached the French blood service, dropping the earlier 'through a supplier'. The entry's own 2026-11-05 section says EFS reports an incident at a refrigeration-equipment supplier (Coolworld per press) and 'No source names Danfoss, Copeland or Dixell equipment for this case'. Re-add the supplier scope or leave the blood service out of the summary."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-08-12/lazarus-operation-dream-job-cve-2026-68820-afd-fudmodule
  claim_id: "34e2b5a5a9"
  url_or_quote: "Rather than attacker-registered infrastructure, the operators run through compromised Roundcube webmail and content-management servers"
  summary: "(low confidence) The sentence predates this fire apart from its hedges. Check Point's TL;DR says the C2 'consists of compromised Roundcube and WordPress servers hosting RelayShell', but its IOC block headed 'SecurityPDF Website & Troy C2' lists envell[.]xyz, enveil[.]online, uxtramine[.]org and two IP addresses, and the Troy backdoor 'supports three Command and Control (C2) servers, each configured with a URL and port'. The contrast with 'attacker-registered infrastructure' (and the Detection-section reasoning 'beats standing up new domains', which Check Point does not state) goes beyond the page; scope it to the RelayShell relay layer."
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-20/abacus-research-ag-erp-supplier-to-swiss-municipalities
  claim_id: "99f19fc10f, 335c081e1b"
  url_or_quote: "whose contact information Abacus says was taken from its mail server"
  summary: "(low confidence) The page says 'Zudem wurde unser Mailserver angegriffen. Der Server wurde überwacht, darum sind nur wenige E-Mails abgeflossen. Es sind jedoch Kontaktinformationen von Mitarbeitenden der Abacus und ihrer Vertriebspartner entwendet worden.' It does not say the contact data came from the mail server; the body's own wording ('the mail server had been attacked too ... but contact information ... was taken') is faithful, the Exposure line and summary ('was taken from its mail server') add the location and attribute it to Abacus."
- code: F11
  category: editorial-advisory
  class: revision
  entry: 2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack
  claim_id: "e865f6ec16"
  url_or_quote: "Danfoss's AK-SM 800A software page now lists software version 5.5.2"
  summary: "The software page is undated and revised in place; 'now lists' (also in the record summary) states a status that can change without the day it was read. Write 'as of 2026-12-20' in the section."
```

## Retro

The claim passages for a version-boundary or hedge claim were word-overlap pointers to the wrong page (KEV, CISA alert); greps of the cached bodies by distinctive token decided every claim in one or two calls per page.
A SRF page's agency credit sits only in the raw HTML (sda/...), not in the extract: the scope's 'other' body path is where to look for byline claims.
None further.
