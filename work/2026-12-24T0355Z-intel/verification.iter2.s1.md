**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-24T05:10:45Z · ended_at=2026-12-24T05:14:07Z · duration_seconds=202

## Verification report: 2026-12-24T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1 (headline modality): confirmed fixed, 'one may let an unauthenticated attacker run OS commands' matches JVN73624238.
- 2 (summary workaround): confirmed fixed, 'until then' with mt.cgi and 'could be retrieved' match mt-933.
- 3 (Data API citation): confirmed fixed, mt-933 carries the Data API clause with 'could', JVN87281170 the unauthenticated attacker and observed attacks.
- 4 (mitigation citations): confirmed fixed, mt-932 carries 'delete mt-wizard.cgi', JPCERT the Data API and mt.cgi restrictions; the new order of the takeaway reads awkwardly (F11 below).
- 6 (event_date): confirmed fixed, 2026-12-22 matches mt-933 'Posted December 22, 2026'.
- 7 (fixed versions uncited): confirmed fixed, JVN87281170 lists 9.3.3, 9.0.13, 8.8.9 and Premium 2.21.
- 8 (PowerCMS): partly fixed, versions and remedy added and correct; the source's note that Cloud's mt-wizard.cgi is already disabled is still missing (F8 below).
- 10 (action scope): applied, both scripts named; the word 'suspicious' is missing for mt-data-api.cgi (F11 below).
- 43-46 (Kansas 'may include' on title, headline, summary, registry): confirmed fixed against the governor's release.
- 47 (claimant range hedge): confirmed fixed, 'may be affected'.
- 48 (CT reason for delay and SSA shutdown): confirmed fixed against the CTDOL 2026-12-22 release.
- 49 (deceased claims): confirmed fixed against the AP text.
- 50 (reliability B): confirmed fixed.
- 51 (event_date 2026-12-07): confirmed fixed against the governor's release.
- Run record single-source line: confirmed; the named sources match the entries' source lists, and no cached CCB, EUVD or Evidian page states exploitation.

### F3 Citation does not support the claim

#1 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · claim 87a2b3490d · "also fix CVE-2026-139968, arbitrary code execution through the Listing Framework that the admin panel and Data API use"
  The impact is stated as bare "arbitrary code execution". The cited movabletype.org mt-933 says the flaw "could allow the execution of arbitrary code". Write "CVE-2026-139968, a flaw in the Listing Framework (used by the admin panel and Data API) that could allow arbitrary code execution".
  class: modality

#2 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · claim b12e81d986 · "Counts of affected states differ by source and date: at least 17 (an unnamed state official, early December) and more than 30 (Kansas)."
  Kansas counts states targeted, not affected: "KDOL was targeted along with over 30 other states" (governor.ks.gov, 2026-12-21). The AP figure counts states whose systems were "hit" (at least 17). Write two populations, e.g. "at least 17 states hit (an unnamed state official, 10 December) and more than 30 others targeted besides Kansas (Kansas, 21 December)".
  class: scope

### F8 Needs more research

#3 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · "as are PowerCMS Cloud and the unsupported 4 series and older"
  PowerCMS Cloud is listed as affected with no word that it is already mitigated, although the cited JVN47533099 says "mt-wizard.cgi on PowerCMS Cloud has already been disabled through maintenance conducted by December 4, 2026". A Cloud customer would read the entry, and "On PowerCMS, delete mt-wizard.cgi", as a pending task. Add to Exposure that Cloud's mt-wizard.cgi was disabled by 4 December (iteration-1 finding 8 named this detail and the fix left it out).
  class: fix

### F11 Editorial / less-is-more flags

#4 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · "Search web access logs for requests to mt-wizard.cgi and mt-data-api.cgi"
  mt-data-api.cgi is the normal Data API endpoint, so searching all requests to it returns legitimate traffic. Six Apart asks for suspicious requests (sixapart.jp 22-1100: "mt-data-api.cgi への不審なリクエストの有無", and the same wording for mt-wizard.cgi). Write "for suspicious requests to mt-wizard.cgi and mt-data-api.cgi", as the Detection line already qualifies.
  class: actions

#5 · 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command · "on PowerCMS delete mt-wizard.cgi ([JVN, 2026-12-09](https://jvn.jp/en/jp/JVN47533099/)). Until then delete mt-wizard.cgi"
  "Until then" now follows the PowerCMS sentence and reads as a PowerCMS interim step, although it means until the Movable Type upgrade. Move the PowerCMS clause to the end of the takeaway, or write "Until Movable Type is upgraded".
  class: fix

#6 · 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas · "from its vendor-run unemployment insurance system, one of more than 30 states it says were targeted"
  In the summary and the registry record summary (claims 380511af7f, 2ba4d4b898) the appositive attaches "one of more than 30 states" to the insurance system, not to Kansas. Write "Kansas, one of more than 30 states it says were targeted, says an AI agent obtained ... from its vendor-run unemployment insurance system".

### Verdict

NEEDS_FIXES (truth: 2, editorial: 1, advisory: 3)

Coverage: not run (post-fix pass)
Claims: 39 in scope, 39 with a verdict row (F3 2, ok 37)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  claim_id: "87a2b3490d"
  url_or_quote: "also fix CVE-2026-139968, arbitrary code execution through the Listing Framework that the admin panel and Data API use"
  summary: 'The impact is stated as bare "arbitrary code execution". The cited movabletype.org mt-933 says the flaw "could allow the execution of arbitrary code". Write "CVE-2026-139968, a flaw in the Listing Framework (used by the admin panel and Data API) that could allow arbitrary code execution".'
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  claim_id: "b12e81d986"
  url_or_quote: "Counts of affected states differ by source and date: at least 17 (an unnamed state official, early December) and more than 30 (Kansas)."
  summary: 'Kansas counts states targeted, not affected: "KDOL was targeted along with over 30 other states" (governor.ks.gov, 2026-12-21). The AP figure counts states whose systems were "hit" (at least 17). Write two populations, e.g. "at least 17 states hit (an unnamed state official, 10 December) and more than 30 others targeted besides Kansas (Kansas, 21 December)".'
- code: F8
  category: needs-more-research
  class: fix
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  url_or_quote: "as are PowerCMS Cloud and the unsupported 4 series and older"
  summary: 'PowerCMS Cloud is listed as affected with no word that it is already mitigated, although the cited JVN47533099 says "mt-wizard.cgi on PowerCMS Cloud has already been disabled through maintenance conducted by December 4, 2026". A Cloud customer would read the entry, and "On PowerCMS, delete mt-wizard.cgi", as a pending task. Add to Exposure that Cloud''s mt-wizard.cgi was disabled by 4 December (iteration-1 finding 8 named this detail and the fix left it out).'
- code: F11
  category: editorial-advisory
  class: actions
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  url_or_quote: "Search web access logs for requests to mt-wizard.cgi and mt-data-api.cgi"
  summary: 'mt-data-api.cgi is the normal Data API endpoint, so searching all requests to it returns legitimate traffic. Six Apart asks for suspicious requests (sixapart.jp 22-1100: "mt-data-api.cgi への不審なリクエストの有無", and the same wording for mt-wizard.cgi). Write "for suspicious requests to mt-wizard.cgi and mt-data-api.cgi", as the Detection line already qualifies.'
- code: F11
  category: editorial-advisory
  class: fix
  entry: 2026-12-24/cve-2026-125615-and-cve-2026-144980-movable-type-os-command
  url_or_quote: "on PowerCMS delete mt-wizard.cgi ([JVN, 2026-12-09](https://jvn.jp/en/jp/JVN47533099/)). Until then delete mt-wizard.cgi"
  summary: '"Until then" now follows the PowerCMS sentence and reads as a PowerCMS interim step, although it means until the Movable Type upgrade. Move the PowerCMS clause to the end of the takeaway, or write "Until Movable Type is upgraded".'
- code: F11
  category: editorial-advisory
  entry: 2026-12-24/ai-agent-attacks-on-us-state-unemployment-portals-kansas
  url_or_quote: "from its vendor-run unemployment insurance system, one of more than 30 states it says were targeted"
  summary: 'In the summary and the registry record summary (claims 380511af7f, 2ba4d4b898) the appositive attaches "one of more than 30 states" to the insurance system, not to Kansas. Write "Kansas, one of more than 30 states it says were targeted, says an AI agent obtained ... from its vendor-run unemployment insurance system".'
```

## Retro

The scope passages were enough to locate every claim; the cost was reading the Japanese Six Apart pages whole to settle the log-check wording.
none
