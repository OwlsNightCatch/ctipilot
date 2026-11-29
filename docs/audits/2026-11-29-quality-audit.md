# Quality audit — 2026-11-29

**Run record:** [runs/2026-11-29/2026-11-29T1406Z-audit.md](../../runs/2026-11-29/2026-11-29T1406Z-audit.md) · **Prompt:** v4.25 · **Window:** 2026-11-22T14:07Z → 2026-11-29T14:07Z (the trailing week since the 2026-11-22 audit)

## Method

Scheduled weekly audit, claimed on `main` before the first spawn (`work/2026-11-29T1406Z-audit/audit.claim`, base `b198a5f`). The open partial claim of cleanup wave 05 (`2026-10-21T1147Z-audit`, `wave=05`) was ignored under Phase 0 step 2.

- **Scope:** 51 entries with activity from the week's seven intel fires (32 filed in the week, 19 older entries the fires updated), each read whole.
- **Out of scope (v4.22):** 16 entries whose only in-window activity is records of the 2026-11-22 audit, plus its two recovered entries (Synology-SA-26:21, Huntress timeroasting), all checked by its own verifier loop.
- **Truth passes:** TA to TF, 266 to 277 claims each, 1,637 in all (`work/2026-11-29T1406Z-audit/truth-T{A..F}.yaml`), every claim answered.
- **Cited-page pre-pass:** `page-checks.txt` raised six WARNs. Four went to the owning truth pass (GL.iNet, N-able Mail Assure, Cacti, SAP); the main agent decided the two on out-of-scope entries (Cisco Expressway, PHP 8.5.13).
- **Coverage re-sweeps:** G1 (vulnerabilities, 46 of 46 sources), G2 (incidents, region and policy, 44 of 44) and G3 (research blogs, 46 of 46), one spawn each.
- **Main-agent reads for the fixes:** about 40 page reads written to `work/2026-11-29T1406Z-audit/bodies/`, among them watchTowr's 4HTTP2ROOT FAQ, The Hacker News and BleepingComputer on Cacti, Cacti's GHSA-5x85-g4vc-gq53, GL.iNet's revised notice and RemoteToHome's incident log, Atlassian's, Elastic's, Broadcom's, Siemens', Mitel's and Splunk's Java4Shell pages, SOCRadar's two BabidiGhost reports and VRT NWS, Rapid7 on CVE-2026-123903, Broadcom VMSA-2026-0009, Synology-SA-26:21, mySites.guru and JoomDonation on Events Booking, Midnight Blue and Danfoss DSA-2026-12-01, Optimizely's public account, SafeDep and StepSecurity on PolinRider, SoftwareOK's Q-Dir history, Splunk SVD-2026-1103, CSIRT Italia on NoMachine, Cisco's Node.js advisory and two EUVD records for SEPPmail.
- **Budget and verifier loop:** 17 of 20 spawns; the verifier loop ran 8 iterations and closed on two consecutive CLEAN passes (7 and 8), residual 0; details in the run record and `work/2026-11-29T1406Z-audit/budget.tsv`.

## Verdict

**27 of 51 entries clean, 20 with imprecisions only, 4 with factual errors.** The truth passes returned 25, 22 and 4; the closing verifier refuted two of their findings, ARTEX/Storm-0940 (the Commission's spokesperson does confirm an AI-generated campaign later in the briefing) and GT13 (Check Point's own sk185169 data marks R81.10 and R81 end of support).

- **The four factual errors:**
  - **Cacti 4HTTP2ROOT** said watchTowr reported no exploitation and quoted it. watchTowr has since revised its FAQ from "no exploitation in the wild has been reported" to "being exploited in the wild", with exploitation captured on 2026-11-27. Cacti has also merged the fix into the 1.2.31 maintenance branch, and its GitHub advisory covers an authenticated variant. The entry moves to `high`.
  - **GL.iNet GoodCloud** said GL.iNet had not explained the flaw. Its notice, revised on 2026-11-23 and 2026-11-26, names a GoodCloud MQTT message-authorization error and an AstroWarp root command injection.
  - **Java4Shell** said Elastic and Atlassian had fixes planned. Both have shipped fixed releases, and Broadcom corrected its Tanzu Foundation Core table.
  - **SAP Project Granite** quoted WirtschaftsWoche for a statement its page does not carry.
- **Publisher revisions remain the largest single cause:** 10 of the 24 non-clean entries in scope, plus Synology-SA-26:21 and Cisco Expressway out of scope. Recommendation 1 stands.
- **Coverage:** the re-sweeps found no uncovered critical or high item. One new finding is recovered (Events Booking CVE-2026-133342, exploited before its fix), and five covered entries gain records from re-sweep leads. Every KEV addition of the week is covered.
- **Verifier convergence regressed:** three of seven fires (11-26, 11-27, 11-28) ended at the 8-iteration cap on NEEDS_FIXES, one (11-29) reached a confirmed CLEAN, and three published on the low-residual early exit.

## Findings — false or erroneous published intelligence

| Entry | Defect | Ground truth | Fix |
|---|---|---|---|
| 2026-11-28 Cacti 4HTTP2ROOT | "watchTowr reports no exploitation"; evidence quote no longer on the revised page; "no statement" from Cacti; `no-patch` | watchTowr FAQ: exploited in the wild, captured 2026-11-27; Cacti merged the 1.2.31 maintenance-branch fix (BleepingComputer, The Hacker News); GHSA-5x85-g4vc-gq53 authenticated variant | `update` with section; `high`; action added |
| 2026-11-23 GL.iNet GoodCloud | "GL.iNet has not said how the flaw worked"; RemoteToHome's reading unconfirmed; firmware 4.7.14 to 4.11.1; removed vendor check and evidence quote | Notice revised 2026-11-23 and 2026-11-26: MQTT authorization error and AstroWarp root command injection; minimums 4.3.31 to 4.11.2; reinstall without settings after suspected access | `update` with section |
| 2026-11-18 Java4Shell | Elastic "plans fixes"; Atlassian "will release"; Tanzu Foundation Core 3.3.10 and 11.0.3 fixed | Elastic resolved in 8.19.26, 9.4.10, 9.5.7, ECE 3.8.7 and 4.2.2; Atlassian update of 2026-11-25 lists fixed Data Center versions; Broadcom: 3.1.19, 3.1.20, 3.3.11, no fixed 11.0; Splunk SVD-2026-1102; Mitel Performance Analytics; Siemens SSA-272816 V1.1 | `update` with section; action and fixed versions |
| 2026-11-28 SAP Project Granite | WirtschaftsWoche quote; Handelsblatt bound to SPIEGEL | WiWo page is a paywalled teaser without the sentence; Handelsblatt cites its own company sources | `correction` with section; quote and source removed |
| 2026-11-24 BabidiGhost | "13 municipalities"; operation ended 2026-11-14 with the API key | SOCRadar (revised 11-25, 11-27; second report): 1.2 million people in 82 Flemish municipalities, activity 2026-10-16 to 11-25, 1,093 Metabase takeovers, Swiss sweep 11-21 to 11-25 | `update` with section; `high`; action added |
| 2026-10-13 Danfoss supermarket attack | Six flaws bounded at 5.3.2; Reuters statement bound to the prosecutor; an eight-task action | Midnight Blue: up to and including 5.4.0, CVE-2026-129713, working exploit; CISA credits Midnight Blue | `update` with section; action trimmed |
| 2026-11-17 OptimJack | Exposure window 07:51 to 22:24 UTC; "not reconciled"; CVSS null | Optimizely account of 2026-11-25: test code from 01:20 UTC, legacy free-trial flow, no confirmed losses; CVE record 7.1 | `update` with section |
| 2026-11-15 PolinRider | No TypeScript variant, Jaeger or HuntRole | SafeDep (528 repositories), StepSecurity (Jaeger, HuntRole VS Code extension) | `update` with section |
| 2026-11-25 VMSA-2026-0011 | No PoC statement; 9.1.1.0200 and 9.0.2.0200 cited to the wrong page | Rapid7 validated a public PoC for CVE-2026-123903 (G1); VMSA-2026-0009 lists those builds | `update` with section; vCenter action added |
| 2026-11-26 SEPPmail 15.1.2 | CVE-2026-124839 pre-auth; CVE-2026-124843 decryption only | NCSC.ch CNA records (EUVD-2026-136345, -136349): authenticated internal attacker plus reboot; token forgery | `correction` with section |
| 2026-11-18 Drupal core | Takeaway checks cited to SA-CORE-2026-019; "the newer flaw is not on the list"; orphaned NCSC.ch source | SA-019 names user 1; StepSecurity the settings.php and install-time checks; KEV 2026-11-27 | `correction` with section |
| 2026-08-28 Claroty Danfoss | "R4.3.1 or later" as the endpoint; no references or entity | DSA-2026-12-01: 5.4.0 and earlier carry CVE-2026-129713 until 5.5.x; CISA alert lists CVE-2023-25914 and -25915 | `correction` with section |
| 2026-11-07 Brotli | Three Cisco products named | Cisco advisory v1.15 lists fixed releases across the portfolio (Duo Authentication Proxy, Secure Workload, Smart PHY…) | `improvement` with section |
| 2026-11-27 SoftwareOK | Vendor "silence" | Q-Dir 12.84 and 12.85 notes: false-positive Windows alert, "no virus was actually present" | `improvement` with section |
| 2026-11-25 Splunk SVD-2026-1103 | S2S crash row unnamed | CVE-2026-131196 (7.5, no workaround) | `improvement` with section; `cves[]` |
| 2026-11-29 NoMachine | One hidden task | CSIRT Italia: a second hidden task in some cases | `improvement` with section |
| 2026-11-24 F5 BIG-IP | CNF dispute only in the sourcing note | The Hacker News: advisory "not vulnerable", CVE record "affected" | `improvement` with section |
| 2026-11-24 Symantec toolkit | Headline "AI-authored" | Symantec: suggests, none conclusive | internal `correction` |
| 2026-11-18 Puppet | Citation dated 2026-11-12 | Release notes undated; fix shipped 2026-11-03 | internal `correction` |
| 2026-11-20 vCenter | Tools range "(the Q&A names 12.x and 11.x)" | VMSA-2026-0009.1 Q&A: 13.x and 12.3.x to 12.5.x | internal `correction` |
| 2026-10-22 PAN-OS | Exposure scope cited to PAN-SA-2026-0015 | Scope is in the CVE-2026-109618 advisory | internal `correction` |
| 2026-11-27 nfs2root | EUVD search URL | EUVD-2026-130020 record | internal `correction` |
| 2026-11-18 Mitel MiCollab | Orphaned CERT-Bund source; process word | — | internal `correction` |
| 2026-11-26 Juniper SSR | Fetch narration in reader text | — | internal `correction` |
| 2026-07-13 Rejetto HFS | T1098.004 and T1090 described, not mapped | GreyNoise | internal `improvement` |
| 2026-10-22 Cisco Expressway (out of scope, pre-pass) | Summary "still says it knows of no malicious use"; superseded evidence quote | Advisory v1.1 (2026-11-23) notes the KEV listing; no direct evidence of active exploitation | `correction` with section |
| 2026-11-20 PHP 8.5.13 (out of scope, pre-pass) | KEV feed citation bound to a CVE-2026-129481 clause | GHSA-g3vh: incomplete fix for CVE-2026-109619 | internal `correction` |
| 2026-11-22 Synology-SA-26:21 (out of scope, G1) | DSM 7.2.x, 7.1 and BeeStation OS "no fix" | Revisions 3 and 4 (2026-11-24, 11-26) list fixes for every branch | `update` with section |

Declined, with reason:
- **ARTEX/Storm-0940 European Commission statement (TC).** Refuted by the closing verifier: the transcript reads "we can confirm that this was an AI generated cyber campaign" later in the briefing. This fire's correction was reverted before publication; the entry is unchanged.
- **GT13 support status (TA).** Refuted by the closing verifier: sk185169's own data lists "R81.10 (EOS), R81 (EOS)". Reverted before publication; unchanged.
- **Xen Orchestra KEV listing (TD).** The entry already says exploited, so the listing is bookkeeping that ships nothing (PD-13); the 2026-11-26 fire made the same call.
- **GeoServer CVE-2026-129242 `exploited` (TF, low confidence).** The entry's body and sourcing note already state that watchTowr's prose names all five CVEs exploited while its table says "not reported".
- **F5 primary source (TE).** F5's K-articles are JavaScript shells to every reader, so they cannot be cited; the national CERTs restate them, which the sourcing note says.
- **Puppet `high` (TB, low confidence).** Unchanged facts since the 2026-11-22 audit kept it `notable` (CA-signed certificate needed).
- **The 2026-10-25 Danfoss record summary** adds a clause no source states (TA). Records are append-only.
- **N-able Mail Assure quote (pre-pass).** Not a defect: the extracted cisa.gov body drops the bullet; two WebFetch reads returned the sentence verbatim.
- **Advisory items (TC):** the vCenter `references[]` back-link, ARTEX's T1588.002 and long sourcing note, and the record summaries "Priority moves to high" and "The entry now carries only…" (append-only).

**Root causes.**
- *Publisher revisions after the entry's last record (10 in scope, plus Synology and Cisco Expressway):* Cacti, GL.iNet, BabidiGhost, Java4Shell, Danfoss, OptimJack, PolinRider, VMSA-2026-0011, SEPPmail and Xen Orchestra (declined). The fires re-read a covered advisory only when something else surfaces it (recommendation 1).
- *Composition (the other 14 in scope, plus PHP out of scope):* SAP's quote was taken from a paywalled teaser; Drupal, PAN-OS and PHP bound a citation to the wrong clause; the Claroty Danfoss record of 2026-11-26 kept "R4.3.1 or later" although DSA-2026-12-01 was out; Splunk, Brotli, NoMachine, F5 and SoftwareOK left source content unsaid; Symantec, vCenter, Puppet and nfs2root carried smaller slips; GeoServer's finding is declined. Juniper, MiCollab and Rejetto were clean and received internal fixes for advisory items.
- *Truth-pass misses (2, refuted):* TC read only the opening statement of the Commission briefing, and TA did not read sk185169's version metadata; this fire's records on both were reverted.
- *Tool gap (2 entries):* a record that removed a source's last citation kept its `sources[]` row (Drupal, by the 2026-11-22 audit's own record; MiCollab, by the 2026-11-27 fire). The `entry-shape` check saw only sources a fire added. Fixed (below).

## Findings — missing or incomplete coverage

**Recovered as a new entry (1):**
- **Events Booking for Joomla, CVE-2026-133342 (2026-11-26).** Unauthenticated blind SQL injection in the public registration form; the Joomla CNA scores it CVSS 4.0 8.7 with exploitation marked attacked; exploited on a live site on 2026-11-24, two days before 5.12.0 and 4.9.7. Filed at `notable` under PD-11(b). No fire swept `mysites-guru` after 2026-11-22 (rotation lag).

**Recovered as records on covered entries:** Synology-SA-26:21 (fixes for every branch), VMSA-2026-0011 (public PoC), Java4Shell (Atlassian, Elastic and Splunk fixes), BabidiGhost (SOCRadar's second report, confirmed by G2) and PolinRider (StepSecurity's Jaeger update, also a G3 item).

**Correctly droppable (G1 13, G2 5, G3 9):**
- **G1:** HPE AirWave HPESBNW05186 (internal management server, no exploit code), Joomla 5.4.11/6.2.1 (no exploitation), ChronoForms 8.0.54 (non-default option), Camunda 7 CVE-2026-109432 (end of life, no exploitation), Webmin 2.670 audit (2.680 released, no exploitation), Hex.pm CVE-2026-129514 (no constituency nexus), Visio CVE-2026-112732, Xen XSA-535, Firefox 161, WHMCS, and the nginx2root Splunk, PHP Synology-SA-26:22 and Ghostscript/Roundcube status tails. Re-judged outside the count: Genetec, Wing FTP and OTRS, with no new fact.
- **G2:** Planet IC (no vector, actor or Swiss party), Basel-Stadt VPN directive (no obligation change), Federal Council answer 26.4364 (dated 2026-11-18), BACS weekly review 47, Austrian Foreign Ministry item.
- **G3:** UK NCSC "Familiar weaknesses, exploited faster" (corroborates the covered BACS and ARTEX entries; generic controls); Group-IB MadApe (no stated link to the Vaud campaign, whose entry already carries the device-code audit and block); Okta and ReversingLabs on O-UNC-053, Check Point on Volant Manticore and Talos "The Great Escape" (each dropped by a fire; the calls hold); UK DWP outage (no vector or actor); three smaller items.

**KEV:** 18 additions since 2026-11-22 (`kev-window.txt`), all covered, with no COVERED-STALE or RANSOMWARE row. Drupal CVE-2026-136716 (2026-11-27) closes the Drupal watch item.

**Backlog:** one open row, AIM Consulting SA (Ticino managed-service provider, Aurora leak-site claim of 2026-11-26), held to 2026-12-12 on a named confirmation condition. The closing verifier's search found no victim, client or press confirmation, so the row stays held. Phase 0 missed it (a grep filter excluded the row) and the G2 brief said the backlog was empty, so the re-sweep did not re-check it.

**Rotational lookback:** one sweep defect (the 2026-11-29 fire swept `synology-security-advisories` and did not notice SA-26:21's revisions 3 and 4), three rotation lags (`mysites-guru`, `rapid7-research` and `stepsecurity-blog`, each unswept after an in-window post that a re-sweep recovered).

## Findings — systemic / operational

1. **Publisher revisions (carried watch item).** 10 of 24 non-clean entries in scope, against 6 of 25 last week. Three of them changed what a defender does: Cacti now exploited, GL.iNet's cause disclosed, Atlassian's Data Center fixes released. Recommendation 1 stands.
2. **Verifier convergence regressed (new; observation).** The 2026-11-26, 11-27 and 11-28 fires ended at the cap on NEEDS_FIXES with 5, 2 and 5 residuals; last week no fire hit the cap on NEEDS_FIXES. Their late findings were mostly low-confidence editorial items, and the residual truth items (Synology SA-26:20 builds, MiCollab vector, Juniper's unreadable bulletin, 1Password framing) were each re-checked here; only the Juniper narration needed a fix. No change ships: one week is not a trend.
3. **Orphaned sources (new; fixed).** See root causes. `tools/check_run.py` `entry-shape` now WARNs when a fire's record removes a source's last citation and keeps its `sources[]` row; test added to `tools/test_check_run.py`.
4. **Promotion bar not acted on (new; observation).** `rts-info-regions-rss` met the bar on 2026-11-25, and the four fires since left it a candidate although the digest listed it in `promotion_due`. Promoted here, with `debian-security-tracker` (six contributing runs before its record existed).
5. **Calibration alarm.** In-scope `high` was 19 of 51 (37%). I re-graded all 19 against the Phase 4 bar and all clear it: each is exploited or has a validated exploit path, plausible constituency exposure and an in-window development (Ruby: plain Rails reaches the flaw and exploit proofs exist). Cacti and BabidiGhost move up, so the window ends at 21 of 52. New entries: 7 of 32 `high` (22%) as the fires filed them, 9 of 32 after the two moves.
6. **Discipline.** `actions[]` on new entries as filed: 18 empty and 14 with one; after this audit's records, 16 empty, 15 with one and 1 with two. Technique density: threat 9.3, vulnerability 2.2, incident 4.9. `exploitation-consistency` passes over the window. `entry-shape` raised the two orphaned sources and Zammad's length. No CVE-sharing pair touching the window lacks a `references[]` link. Registry: 30 non-product records added by the fires. `actor:onyx-sleet` may be Microsoft's name for `actor:andariel`; no cited source states it, so they stay separate.
7. **Sources.**
   - The snapshot flagged `bfv-verfassungsschutz-de` (recipe failing). The feed now answers HTTP 503 to WebFetch as well, a server-side outage that never demotes; noted.
   - ESET's research moved to eset.com/blog/en (G3); `url` and `fetch_method` moved.
   - `sans-isc` reads again (note).
   - No `webfetch-only` record.
8. **Telemetry.**
   - Seven daily fires (gap 24 h, no coverage hole), 1.4 to 4.9 h each, all `publish_status: ok`.
   - The jina pool (context only) has every key exhausted; the fires and re-sweeps read through the direct rungs.
9. **Fix effectiveness (2026-11-22 audit).**
   - It shipped no prompt or tool change.
   - `igel-kb-security` was swept on 2026-11-23.
   - The Synology recipe the 2026-11-22 fire set works: the 11-29 fire read the listing. That sweep missed the revisions (item 1).
   - ATT&CK pin current (v20.1).

## Fixes shipped in this commit

- **Records:** 28 entries carry one record each: 9 updates, 13 corrections (8 internal) and 6 improvements (1 internal).
- **New entry (1):** Events Booking CVE-2026-133342.
- **Tool:** `tools/check_run.py` `entry-shape` orphaned-source WARN, with a test in `tools/test_check_run.py` (10 of 10 pass), exercised against the two real cases in git history.
- **`state/cves_seen.json`:** CVE-2026-133342 and CVE-2026-131196 added; 30 `last_seen` dates bumped.
- **Sources:**
  - `eset`: `url` and `fetch_method` moved to eset.com/blog/en.
  - `rts-info-regions-rss` and `debian-security-tracker` promoted to active.
  - Notes on `bfv-verfassungsschutz-de` and `sans-isc`.
- **Registry:** no change (`sync_products.py`: 0 new).
- **Warning sweep:** Phase 0 `check_run.py --all` stood at 0 warn · 0 fail · 30 acknowledged. No acknowledgment was added or removed; all 30 rows still silence a live warning. The build emits no self-check warning.
- **No prompt change.**

## Recommendations (operator decisions, not shipped)

1. **A revision re-read for covered advisories** (carried from 2026-11-01). This week 10 of 24 non-clean entries in scope were publisher revisions. One of them was an exploitation statement that stood unrecorded for about a day (Cacti).
2. Unexploited critical vendor bundles (carried from 2026-10-11).
3. **Bring the over-length entries back within the bound** (carried). Still over 550 words: Publica 1,100, Zammad 1,033, eMudhra 878 and AhsayCBS 599.
4. Legacy repair pace (carried from 2026-09-30).
5. Non-adversarial items (carried from 2026-10-11).
6. Effort settings (carried from 2026-10-18): try `high` on the main agent; keep `xhigh` on research and verifier.

## Watch items

- **Publisher revisions** (carried): 10 entries in scope this week. Resolution: recommendation 1 adopted, or the weekly truth pass keeps catching them.
- **Over-length entries** (carried): see recommendation 3.
- **Pre-existing text for the next truth pass** (new): the Juniper Session Smart entry's summary, sourcing note and 2026-11-27 section still say Juniper's bulletin could not be read; the Danfoss supermarket entry labels Midnight Blue's post 2026-11-11, while the page prints only "November, 2026". Resolution: fixed through a record, or confirmed as stated.
- **This fire's own records** (new): the OptimJack entry's `evidence[]` still quotes the superseded 07:51 to 22:24 window; the Drupal 2026-11-18 record does not declare its frontmatter summary edit, and the SEPPmail 2026-11-26 record does not mention two removed analysis sentences. Resolution: the next record on each entry declares the change.
- **Cleanup wave 05 claim** (carried): still open since 2026-10-21. Resolution: the waves resume, or the claim is withdrawn.
- **Verifier cap hits** (new): three fires at the cap this week. Resolution: two clean weeks, or a measured cause.
- **`bfv-verfassungsschutz-de` outage** (new): HTTP 503 on every transport on 2026-11-29. Resolution: the feed reads again, or a recipe change.
- **Drupal SA-CORE-2026-017 exploitation** (closed): CISA KEV lists CVE-2026-132165 (2026-11-24) and CVE-2026-136716 (2026-11-27).
- **Publica NZZ quotes** (closed): G2 read both NZZ articles in full with `extract`; all four German sentences appear verbatim.
- **Legacy queue, non-CVE duplicates, out-of-week findings** (carried): owned by the cleanup program (`docs/cleanup/STATUS.md`).
