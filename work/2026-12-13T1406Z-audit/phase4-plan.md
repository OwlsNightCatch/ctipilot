# Phase 4 plan (main agent working list, 2026-12-13T1406Z-audit)

Truth verdicts: 28 clean / 45 (17 non-clean: 15 imprecision, 2 factual-error).

## Entry records (one per entry this fire; status: todo/done/declined)
| # | Entry | Source of finding | Planned type | Status |
|---|---|---|---|---|
| 1 | 2026-10-13/danfoss… | TA: DSA-2026-12-02 rev 11-30 exploited; title/actions[1] PoC scope; cvss 8.2 source; "of 12 November"; CERT-FR closed | update | done |
| 2 | 2026-11-02/xerox… | TA: v4/v5 PDFs 404 → v6/v7; event_date | correction | done |
| 3 | 2026-11-29/booba… | TA: "in at least one case" hedge | correction | done |
| 4 | 2026-08-15/france-dgfip… | TB factual-error: Triage line superseded; uncited analogies; F11 internals; length 692/550 | correction | done |
| 5 | 2026-10-09/publica… | TB: Publica 4th newsletter 7.12; BPK 10.12; length 1100/550 | update | done |
| 6 | 2026-10-22/artex-storm-0940… | TC low: Wiz sourcing_note clause | improvement/correction (verify) | done |
| 7 | Gambit (2026-12-07?) | length 1515/1100 | improvement internal trim | done |
| 8 | 2026-11-10/n-able… | TD: Rapid7 revision 2026.4.1.57; must→should; sourcing_note | update | done (correction) |
| 9 | 2026-11-18/java4shell… | TD: Broadcom 4th product; Fortinet 7; Splunk 26.7.2; Citrix Scout | update/correction | done (correction) |
| 10 | 2026-12-10/linux-bpf… | TD low F8: KEV text states LPE | improvement | done (improvement) |
| 11 | 2026-12-10/nemesiis… | TE F4 Huntress #8; KEV-CONTRADICTED; G1#4 Siemens; G3#1 Infrawatch; G3#2 Acronis | update | done (update) |
| 12 | 2026-12-07/exchange… | TE low: "again on 2026-12-08" | correction (verify) | declined: 12-10 verifier read "Updated Dec 08, 2026, Version 9.0" |
| 13 | 2026-12-01/codesys… | TE: Limes no M241; Limes figures rev 12-10 | update | done (correction: Limes revised pages) |
| 14 | 2026-12-12/jira… | TE: JSM DC also affected | correction | done (correction) |
| 15 | 2026-12-10/f5-big-ip-apm… | TF: EUVD date claim | correction | done (correction) |
| 16 | 2026-11-25/greynoise-gt13… | TF: "at least" placement + kev-tag CVE-2026-61500 | correction | done (correction + cisa-kev) |
| 17 | 2026-12-12/magnolia… | TF: 6.4.12-sp2 framing | correction | done (correction) |
| 18 | 2026-12-07/extendthemes… | TF factual-error + G3#4 | update | done (update) |
| 19 | 2026-12-11/plume-castle… | KEV-UNTAGGED CVE-2026-56164 | kev-tag internal | done (kev-tag internal) |
| 20 | 2026-11-19/nginx2root… | G1#5 new fix versions; G3#3 AhnLab traces | update | done (update) |
| 21 | 2026-11-07/brotli… | G1#6 SAP note | update | done (update) |
| 22 | Bedag | G2#1 (check date vs unswept tail) | ? | declined: 12 Dec status no material delta; 13 Dec 14:00 in unswept tail |

## Recovered new entries
- Ivanti ITSM CVE-2026-126124 + vTM CVE-2026-141275 (G1#1): PD-11(b) "anonymous single-request path to admin control" (vTM) + honeypot exploit attempt; dropped by 12-10 and 12-11 fires. Priority high.

## Correctly droppable (G items), reasons in report § 4
G1#2 Drupal Webform (no exploitation; anon XSS needs admin view; RCE authenticated) — note drupal-security feed items untriaged by fires
G1#3 Linux UAR (local, no exploitation)
G1#7–28 borderline as returned
G2#2 Gironde/Megalis (no vector; 12-06 drop stands), G2#3–18 borderline; G2#7 Abacus → watch item
G3#5 Emperador Symantec (12-10 drop stands), G3#6–15 borderline
