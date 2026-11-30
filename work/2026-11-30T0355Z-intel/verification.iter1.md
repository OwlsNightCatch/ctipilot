**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-11-30T04:31:32Z · ended_at=2026-11-30T04:40:36Z · duration_seconds=544

## Verification report — 2026-11-30T0355Z-intel (iteration 1)

Scope: 32/32 ledger claims walked (verdict rows in verification.iter1.claims.yaml; ledger coverage reports 32/32 answered, 0 missing). Sources fetched this iteration: Hunt.io report (extract + raw HTML; datePublished Nov 25 confirmed), CloudSEK report (extract + raw HTML; datePublished 2026-11-29), Tribune de Genève 2026-11-27 article and its 2026-11-25 predecessor, Libnanews, watson.ch (raw HTML: published 2026-11-26 06:49 CET, "mercredi" = 2026-11-25), FrenchBreaches TPG page, evomoov.ch (empty iframe shell). Attack IDs checked against the pinned ATT&CK v20.1 (all 16 ids in the two entries are active). Updated-entry contract (4c) checked with git diff: every changed frontmatter line is covered by the record's `fields`; the section and record share `at` 2026-11-30T04:28:01Z; `updated_at` mirrors it; main analysis about 540 words by raw token count (limit 550); no superseded statement left standing.

### Unsupported / hallucinated facts

- **#1 (low confidence) — tpg-geneva-webshop-data-leak-phishing-wave, headline.** Quote: "TPG Geneva: webshop incident exposed customer data used in phishing; employer platforms offline". Tribune de Genève: "aurait permis à des tiers non autorisés d’accéder aux informations personnelles d’une partie de sa clientèle" and "données potentiellement compromises"; Libnanews: "des tiers ont pu avoir accès". The entry's own title and summary say "could have", and its sourcing_note says "TPG's wording is conditional". Fix: carry the conditional in the headline.
- **#2 (low confidence) — tpg-geneva-webshop-data-leak-phishing-wave, title / summary / Exposure.** Quotes: title "the employer and public-body subscription platforms are offline"; summary "the evomoov platforms that employers and public bodies use to manage subscriptions"; Exposure "staff or members enrolled through evomoov by employers and public bodies". TdG and Libnanews say only "plateformes de gestion evomoov destinées aux employeurs et aux collectivités"; neither says subscriptions or enrolled staff. Only the uncited FrenchBreaches page says "gestion d'abonnements". Fix: drop the subscription qualifier or cite it; soften the Exposure clause.

### Needs more research

- **#3 (low confidence) — hunt-io-open-directories-swiss-tax-office-ntds-ifm, Exposure / foothold clause.** "one unpatched Metabase flaw" / "Metabase instances not on a fixed release": CloudSEK names it (Chain A: "Metabase CVE-2026-72898"), the store covers it in 2026-08-09/metabase-unauth-sqli-zeroday-exploited-framework-tally (already in references[]), but the entry never names the CVE. Name it with the CloudSEK cite.

### Editorial / less-is-more flags (advisory)

- **#4** hunt-io record summary ends "joins the entry" (reader-facing narration of the entry); end it after "AzCopy exfiltration".
- **#5** hunt-io: the `## Update` section restates body paragraph 3 almost verbatim; trim one.
- **#6** hunt-io techniques[]: CloudSEK describes scheduled-task creation and copying to administrative shares (both in the Detection line) with no id such as T1053.005 / T1021.002 in techniques[].
- **#7** tpg: sourcing_note is three sentences with a fetch-failure note and a composition rationale ("is not used"); contract is two sentences of provenance.
- **#8** tpg: seven-sentence (~230 words) body on a routine no-vector, no-actor incident; the phishing behavior beyond the impact keeps it from being a drop, but the timeline and notification chain compress.

### Single-source items missing [SINGLE-SOURCE] flag

- **#9 (low confidence) — hunt-io, `verification: multi-source`.** CloudSEK mentions the Swiss tax office once, as "the Swiss tax office described in Hunt.io’s report"; the entry's sourcing_note itself says "no source shows what happened inside the Swiss environment beyond Hunt.io's account", and the Rhysida attribution rests on CloudSEK alone. The note carries the caveat; consider whether the label overstates.

### Checks that came back clean (no finding)

- All 10 CloudSEK-derived claims and all 8 Hunt.io-derived claims on the updated entry match their pages; the 4 CloudSEK evidence quotes and the Hunt.io quotes are verbatim; CloudSEK's victim roster is an image (country_targeted.png) and "Swiss" occurs once in the page, as the section states.
- TPG: every cited clause matches TdG / Libnanews / watson (data fields, no customer count, evomoov and shop offline, complaint, BACS and FDPIC informed, "never asks for personal or bank data", no access route or actor). Dates: TdG 2026-11-27, Libnanews 2026-11-28, watson 2026-11-26 all equal the sources' datelines; "mercredi" = 2026-11-25.
- No prior TPG coverage in the store, no CVE overlap, no registry alias miss (actor:rhysida exists and is used). Classification blocks present and in vocabulary on both (B/2 and B/3); no org_triage, no watchlist, actions empty on both, no IOC, no em dash outside the section heading.
- Priority: TPG `routine` and Hunt.io `notable` both defensible (Hunt.io victim unnamed, transfer unconfirmed, Swiss claim on two vendors' reading; not a plain high).

### Missed angles

None evidenced. Coverage looks complete for a weekend lull: the triage drops (DWP out-of-nexus with no vector or actor, ChronoForms, Tomcat, Basel-Stadt DSB, SNL Lugano) are defensible, and the Basel-Landschaft incident of 2026-11-19 is already carried (2026-11-21/basel-landschaft-97000-cross-border-work-permits-stolen). Two searches for fresh in-window Swiss or exploited-CVE items returned nothing dated 2026-11-29/30.

### Verdict

NEEDS_FIXES (truth: 2, editorial: 2, advisory: 5)

All four non-advisory findings are marked low confidence; none is a hallucinated URL or a wrong fact about the Hunt.io / CloudSEK material. The remaining risk is wording on the TPG entry (conditional vs asserted exposure; "subscription").

### Findings summary (machine-readable)

See work/2026-11-30T0355Z-intel/verification.iter1.findings.yaml (9 records).
