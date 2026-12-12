**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-12T05:25:33Z · ended_at=2026-12-12T05:33:19Z · duration_seconds=466

## Verification report: 2026-12-12T0356Z-intel (iter4.s1, role post-fix)

### Deltas

- 1. run-record Huntress/ARTEX note: the ARTEX wording is gone and the note now rests on Huntress; Update #7 (first exploitation observed on December 8) confirmed, but the Background paragraph says only 'On December 9, Huntress observed exploitation', so the '2026-12-09 for the first' half is slightly overstated (low-confidence F4 filed, advisory).
- 2. ncsc-csh bridge_uses: confirmed fixed, ncsc-csh post 13353 is the CVE-2026-105519 IIS advisory and 13320 the CVE-2026-142748 one; 13354 NetScaler, 13358 and 13359 Apache httpd, 13336 PaperCut also match their titles.
- 3. Coverage gaps ne.ch line: confirmed fixed, the 2026-12-09 ne.ch communique is cached and readable (2a9575caabac6344); the wording now limits the unreachable item to the 2026-12-11 communique.
- 7. Vite mass-scanning sentence: confirmed fixed, CSA (17 September 2026) says F5 Labs reported a mass scanning campaign exploiting CVE-2026-39364, a different CVE than CVE-2026-140097, and the entry now says so.

### F3 Citation does not support the claim

#1 · 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads · claim 9fae72200e · "An unauthenticated request can therefore inject an import that pulls a file from outside the project into the module graph ([ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792))"
  (low confidence) The EUVD text reads 'A remote unauthenticated attacker can inject an import that adds an outside file to the server.fs module allow list'; 'module graph' and 'outside the project' are the Vite advisory's PoC wording ('This pulls /tmp/decoy-secret.txt into the module graph', '# outside the project'), not EUVD's. Same mechanism, but the clause borrows a detail from the co-cited page. Use EUVD's allow-list wording or cite the GHSA advisory for the module-graph phrasing.
  class: scope

### F4 Unsupported / hallucinated facts

#3 · runs/2026-12-12/2026-12-12T0356Z-intel · "Vite: the vendor advisory and CISA's KEV entry restate one origin, recorded `single-source` because a github.com advisory is not a national CERT page."
  (low confidence) The Vite GHSA (published 2026-11-10, updated 2026-11-30) carries no exploitation statement at all, and CISA's KEV page gives no origin for its evidence ('based on evidence of active exploitation'); the entry's own sourcing_note says CISA's KEV listing and ENISA's EUVD record are the only statements of exploitation. The two do not 'restate one origin'. Reword the note: exploitation rests on CISA and its EUVD mirror alone, the advisory owns the technical facts.
  class: attribution

#4 · runs/2026-12-12/2026-12-12T0356Z-intel · "Huntress dates the first NemesIIS exploitation it saw 2026-12-08 in one paragraph and 2026-12-09 in another"
  (low confidence) Huntress Update #7 says 'impacted since the first exploitation we observed on December 8'. The Background paragraph says only 'On December 9, Huntress observed exploitation of NemesIIS against multiple IIS servers' with no 'first'; the only other 'first' is 'The first request in one of the incidents we analyzed'. So the page dates its first observation once (12-08) and an observation on 12-09, which is not a contradiction about the first. Reword to 'Huntress says it first observed exploitation on 2026-12-08, while its Background paragraph reports observing exploitation on 2026-12-09'.
  class: date

### F14 Quantifier without source

#2 · 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center · "Belgium's CCB warned on 2026-12-09 that a public proof of concept exists and no exploitation was confirmed"
  (low confidence) The CCB advisory covers CVE-2026-21606 only ('CVE/CVSS: CVE-2026-21606: 8.7'; 'CVE-2026-21606 is a path traversal vulnerability ... A public proof of concept (PoC) is available. However, no exploitation in the wild has been confirmed.'); DSR likewise ties the Nuclei template to CVE-2026-21606. The summary and the body sentence on the CCB follow the two-CVE introduction without naming the CVE, so a reader takes the PoC and the no-confirmation statement as covering both flaws, while cves[] marks poc-public on CVE-2026-21606 only. Name CVE-2026-21606 in that clause.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (December 8 Patch Tuesday items, Exchange CVE-2026-145693, TeamCity CVE-2026-136858 and Azure APIM CVE-2026-139934 are already in the store; the one KEV addition in the window is the Vite entry)
Claims: 36 in scope, 36 with a verdict row (F3 1, ok 35)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: scope
  entry: 2026-12-12/cve-2026-140097-vite-dev-server-request-injection-reads
  claim_id: 9fae72200e
  url_or_quote: "An unauthenticated request can therefore inject an import that pulls a file from outside the project into the module graph ([ENISA EUVD, 2026-11-30](https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-139792))"
  summary: "(low confidence) The EUVD text reads 'A remote unauthenticated attacker can inject an import that adds an outside file to the server.fs module allow list'; 'module graph' and 'outside the project' are the Vite advisory's PoC wording ('This pulls /tmp/decoy-secret.txt into the module graph', '# outside the project'), not EUVD's. Same mechanism, but the clause borrows a detail from the co-cited page. Use EUVD's allow-list wording or cite the GHSA advisory for the module-graph phrasing."
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-12/cve-2026-21606-and-cve-2026-21607-jira-software-data-center
  url_or_quote: "Belgium's CCB warned on 2026-12-09 that a public proof of concept exists and no exploitation was confirmed"
  summary: "(low confidence) The CCB advisory covers CVE-2026-21606 only ('CVE/CVSS: CVE-2026-21606: 8.7'; 'CVE-2026-21606 is a path traversal vulnerability ... A public proof of concept (PoC) is available. However, no exploitation in the wild has been confirmed.'); DSR likewise ties the Nuclei template to CVE-2026-21606. The summary and the body sentence on the CCB follow the two-CVE introduction without naming the CVE, so a reader takes the PoC and the no-confirmation statement as covering both flaws, while cves[] marks poc-public on CVE-2026-21606 only. Name CVE-2026-21606 in that clause."
- code: F4
  category: hallucinated-fact
  class: attribution
  entry: runs/2026-12-12/2026-12-12T0356Z-intel
  url_or_quote: "Vite: the vendor advisory and CISA's KEV entry restate one origin, recorded `single-source` because a github.com advisory is not a national CERT page."
  summary: "(low confidence) The Vite GHSA (published 2026-11-10, updated 2026-11-30) carries no exploitation statement at all, and CISA's KEV page gives no origin for its evidence ('based on evidence of active exploitation'); the entry's own sourcing_note says CISA's KEV listing and ENISA's EUVD record are the only statements of exploitation. The two do not 'restate one origin'. Reword the note: exploitation rests on CISA and its EUVD mirror alone, the advisory owns the technical facts."
- code: F4
  category: hallucinated-fact
  class: date
  entry: runs/2026-12-12/2026-12-12T0356Z-intel
  url_or_quote: "Huntress dates the first NemesIIS exploitation it saw 2026-12-08 in one paragraph and 2026-12-09 in another"
  summary: "(low confidence) Huntress Update #7 says 'impacted since the first exploitation we observed on December 8'. The Background paragraph says only 'On December 9, Huntress observed exploitation of NemesIIS against multiple IIS servers' with no 'first'; the only other 'first' is 'The first request in one of the incidents we analyzed'. So the page dates its first observation once (12-08) and an observation on 12-09, which is not a contradiction about the first. Reword to 'Huntress says it first observed exploitation on 2026-12-08, while its Background paragraph reports observing exploitation on 2026-12-09'."
```

## Retro

The scope listed only 36 claims across four entries, so a page-by-page grep batch (CISA, EUVD, GHSA, CSA, Jira tickets, CCB, Fortinet, HashiCorp, Aikido) settled almost everything in six calls.
Run-record truth checks (probe counts, hub post titles, backlog, entity registry) have no ledger rows, so each costs a manual call; a small 'run-record facts' table in the scope would save about five calls.
