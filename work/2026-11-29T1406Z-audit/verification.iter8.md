**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-11-29T17:31:22Z · ended_at=2026-11-29T17:50:50Z · duration_seconds=1168

## Verification report — 2026-11-29T1406Z-audit (iteration 8, confirmation pass)

Scope read cold: the recovered Joomla Events Booking entry (whole), the 28 `updated_entry_ids` (this fire's section, `fields`, changed analysis sentences and record summary, each against `git diff b198a5f8`), the run record, and `docs/audits/2026-11-29-quality-audit.md` against disk. Earlier verification reports were not read. Claim ledger `claims.iter8.yaml`: 195 of 195 claims answered in `verification.iter8.claims.yaml` (`claim_ledger.py --coverage 8`: 195/195, 0 missing), every row `ok`. Every cited URL of the ledger (64) was fetched this iteration with `extract` (or `WebFetch` for the three cisa.gov alerts and drupal.org's SA-CORE-2026-019, `cisa-kev` for the catalogue, raw `url` for the GL.iNet, Midnight Blue, Elastic and GHSA pages). No prior-iteration deltas block was attached (previous iteration returned CLEAN).

Gate: `python3 tools/check_run.py 2026-11-29T1406Z-audit` returns 56 pass, 0 warn, 1 fail (the verification-confirmation row this pass resolves); quote-literal and citation-cve pass.

### Editorial / less-is-more flags (advisory)

F11 #1 (low confidence, pre-existing), `2026-10-13/danfoss-ak-sm-ak-sc-french-supermarket-refrigeration-attack`: "On 2026-11-11 Midnight Blue reported ..." The page prints only "November, 2026"; its raw HTML carries no article date; The Hacker News (2026-11-16) says "earlier this week". Label unconfirmable; already a report watch item.

F11 #2 (low confidence, pre-existing), `2026-11-26/juniper-session-smart-cve-2026-103406-unauth-root-rce`: "(the bulletin page itself could not be read)" remains in the summary, sourcing_note ("whose text was not available") and the 2026-11-27 section; already a report watch item.

F11 #3 (low confidence), `2026-11-17/optimjack-poisoned-vendor-scripts-skimmer-iphone-router`: evidence[] still carries "during the exposure window (07:51 to 22:24 UTC, 16 November 2026)." (verbatim, attributed) while the new section and actions[2] start the window at 01:20 UTC.

F11 #4 (low confidence), `2026-11-18/drupal-core-critical-release-2026-11-18-psa-2026-11-16`: the frontmatter summary gained "CVE-2026-136716 on 2026-11-27" (true: KEV feed dateAdded 2026-11-27) but neither the record summary nor the new section mentions the summary edit.

F11 #5 (low confidence), `2026-11-26/seppmail-15-1-2-gina-template-injection-account-takeover`: two analysis sentences removed ("The page does not state the CVSS vector of any score."; "These checks follow from the mechanisms the vendor names; the page publishes no indicator.") with no mention in the record summary or section; the Detection line now carries no provenance note.

F11 #6 (low confidence), Joomla Events Booking and BabidiGhost: `event_date` is the underlying-event date (2026-11-24; 2026-10-16), not the primary source's publication date (2026-11-26; 2026-11-20), against the pipeline.md parenthetical. Store practice for incidents uses the event date; declined at iteration 5.

### Checks that held (summary of evidence)

- Recovered entry (CVE-2026-133342): every clause matches mySites.guru's blog (2026-11-26), its CVE record page and JoomDonation's changelog ("Please update ASAP. Details will be published later"); CVSS 4.0 8.7, "attacked", range 1.0.0 to 5.11.0, 5.12.0 and 4.9.7, exploitation seen 2026-11-24 on one site, the July 5.8.1/5.8.2 fixes unrelated; `single-source` with a provenance note, classification B2 (mysites-guru is reliability B in sources.json); `notable` is defensible.
- Updated entries: each section is the same finding with a genuine, inline-cited delta; each `fields` list, record summary and frontmatter change reads against the cited page (Danfoss DSA-2026-12-01 and Midnight Blue 5.4.0; Cisco advisory v1.1; Cisco Node.js v1.15 table; SafeDep 528 repositories, StepSecurity Jaeger and HuntRole; Optimizely 01:20 timeline and EUVD 7.1; Atlassian, Elastic, Tanzu, Splunk SVD-2026-1102, Mitel rev 2.0, Siemens V1.1; Drupal user 1 and StepSecurity settings.php; PHP GHSA-g3vh and GHSA-2fjv; Synology revisions 3 and 4; GL.iNet notice and RemoteToHome (51 routers, 4.7.0 to 4.11.0, state file, crond check gone); SOCRadar's two reports, VRT, ZATAZ; F5 advisory/CVE-record disagreement; Symantec "suggest ... none conclusive"; Rapid7 PoC; Splunk CVE-2026-131196; SEPPmail NCSC.ch CNA records; SoftwareOK 12.84/12.85 notes; EUVD-2026-130020; watchTowr "exploited in the wild", BleepingComputer/THN merge, GHSA-5x85-g4vc-gq53; SAP/BleepingComputer and Handelsblatt; CSIRT Italia second task and 7zr.exe). The refuted audit findings (ARTEX Commission transcript "we can confirm that this was an AI generated cyber campaign"; GT13 sk185169 "R81.10 (EOS), R81 (EOS)") hold.
- Supersession: no unreplaced statement in a main analysis, headline, summary, labelled line, action or `cves[]` that the newest section disproves (grep for stale "no fix", "OnGoing", "not exploited", "has not said", "plans fixes" across the updated entries came back empty outside dated history and append-only record summaries).
- Record contract: all 28 entries' last record carries run 2026-11-29T1406Z-audit; 8 + 1 internal records have no section, the other 19 have a matching section; `updated_at` moves only on the 9 non-internal `update` records.
- Style: no em dash outside `## <Type> — <at>` headings, no workflow vocabulary in reader text, no IOC in the added lines.
- Report and run record vs disk: 1,637 claims (277+266+275+273+271+275); 25/22/4 truth results; 51 in scope (32 new, 19 older), out of scope 18; priorities 19 of 51 high before and 21 of 52 after (new entries 7 then 9 of 32); actions as filed 18 empty/14 one, now 16/15/1; technique density 9.3/2.2/4.9; 28 records (9 update, 13 correction of which 8 internal, 6 improvement of which 1 internal); verifier convergence (11-26, 11-27, 11-28 at the cap with 5, 2, 5 residuals; 11-29 CLEAN; 11-23 to 11-25 early exit; last week's cap hit was a CLEAN); six page-check WARNs; 30 non-product registry additions by the fires; `cves_seen.json` +2, 30 `last_seen` bumps; sources.json eset/rts/debian/bfv/sans changes; `test_check_run.py` 10/10; backlog AIM Consulting SA held to 2026-12-12; over-length 1,100/1,033/878/599; 30 acknowledgments, none changed; no CVE-sharing pair touching the window without a `references[]` link.
- Missed angles: KEV window diff (18 additions) all covered; the re-sweep drops are defensible; a search for Swiss municipal/cantonal incidents surfaced only Basel-Landschaft (2026-11-19, already filed 2026-11-21). Coverage looks complete.

### Verdict

CLEAN

Counts: truth=0, editorial=0, advisory=6 (all F11, low confidence; two are pre-existing watch items).

### Findings summary (machine-readable)

See `work/2026-11-29T1406Z-audit/verification.iter8.findings.yaml` (six F11 advisory records).
