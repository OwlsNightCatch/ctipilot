# Quality audit — 2026-12-13

**Run record:** [runs/2026-12-13/2026-12-13T1406Z-audit.md](../../runs/2026-12-13/2026-12-13T1406Z-audit.md) · **Prompt:** v4.120 executed, v4.121 shipped · **Window:** 2026-12-06T14:06Z → 2026-12-13T14:06Z (the trailing week since the 2026-12-06 audit, 168 h gap)

- Facts (generated): 1 new entry (vulnerability/high) · 41 changelog records on 41 existing entries (correction 13, improvement 4, update 24; 20 internal) · 2 registry keys added · cves_seen +16 new, 0 bumped · KEV window 12 addition(s), 2 not covered (1 unmentioned, 1 mention-only) · 1 open backlog row (Swiss wastewater treatment plant held to 2026-12-21) · probe of 343 sources: failed 6, new 68 (66 items), partial 8, quiet 261 (252 left out of the slices) · re-sweep items G1 28 (22 borderline), G2 18 (16 borderline), G3 15 (10 borderline) · truth passes 45 entries (clean 28, factual-error 2, imprecision 15) · fixes after a last verifier pass 7 (held 7).

## 1. Method

Scheduled weekly audit, claimed on `main` before the first spawn (`work/2026-12-13T1406Z-audit/audit.claim`, base `bdc1ea14`). An older claim on `main` (`2026-10-21T1147Z-audit partial wave=05`) was ignored: the operator closed cleanup waves 05 to 10 on 2026-12-04.

- **Fires in the window:** five intel fires, 2026-12-07T0356Z to 2026-12-13T0356Z (`sweep-gaps.txt`). The intel schedule was paused after the 12-07 fire and resumed with the 12-10 fire, which swept the gap. The only unswept stretch is the tail after the last fire, 2026-12-13T03:56Z to 14:06Z (10.2 h), which the next fire's window covers.
- **Truth passes:** TA to TF (`cti-research`), 45 entries read whole, 1,832 claim rows, every claim answered (`work/2026-12-13T1406Z-audit/truth-T{A..F}.yaml`). Each pass also re-read the fixes made after its fires' last verifier pass: 7 leads, all 7 held.
- **Cited-page pre-pass:** `page-checks.txt` raised 1 WARN at Phase 0 (the Rapid7 evidence quote on N-able, fixed). A re-run over the window after the fixes (`--page-checks-since 2026-12-06`) raised three more on entries this fire touched only through internal records: the IONIX source date on JFrog (fixed) and two CVSS scores no cited page prints (TYPO3 CVE-2026-119621, MONAI Label CVE-2026-133968). The closing verifier found the same on TYPO3's other rows, so all ten TYPO3 scores and the MONAI score were set to null (section 10).
- **Coverage re-sweeps:** G1 (vulnerabilities), G2 (incidents, home region and policy) and G3 (research blogs), one spawn each, 61 items returned.
- **KEV window:** 12 additions, 10 covered. F5 AI Guardrails and Red Team CVE-2026-144435 is MENTION-ONLY and WhatsApp CVE-2026-23871 NOT COVERED; both are borderline drops with their reasons in section 4 and the run record. The store-wide check found 22 KEV-listed CVEs whose entries said exploited without `cisa-kev`; all are tagged now (0 left).
- **Page reads:** the run's shared cache holds 1,432 page bodies from the truth passes, the re-sweeps and the main agent's confirm-before-reverse reads.
- **Budget:** 19 of 20 spawns (6 truth passes, 3 re-sweeps, 10 verifier shards), 2,931,201 sub-agent tokens, 1,385,418 of them in the closing loop (`budget.tsv`).
- **Closing verifier loop:** four iterations (4, 3, 2 and 1 shards), every claim in scope answered each time, all NEEDS_FIXES: truth plus editorial 29, 12, 9 and 2. The ten verifier spawns the budget allows ran out at iteration 4, so the loop ended as a budget cut with residual 2 (two date clauses on JFrog and Ivanti, narrowed to the sources' report dates but not re-read). Work the budget did not reach: a confirmation pass, and the fix-check rule 5 would have run on those two fixes. One `(pre-existing)` advisory finding, Synology's DSM 6.2 fix on the nginx entry, was applied in the loop instead of carried forward; iteration 4 read it.

## 2. Verdict

**28 of 45 entries clean, 15 with imprecisions only, 2 with factual errors.** As last week, the largest class of non-clean verdicts (7 of 17) is publisher revisions that landed after the entry's last record: Danfoss, Xerox, N-able, Java4Shell, CODESYS, F5 APM (an EUVD record) and ExtendThemes. No IOC, fabricated quote or unsourced attribution was found.

- **The two factual errors:**
  - **DGFiP** said the intrusion cluster involved no malware. The CNIL found spyware on agents' personal computers, and the entry also carried uncited comparisons and an unsupported detection claim. Corrected.
  - **ExtendThemes** said there was no fix to download, the SiteLeads and iConvert feeds were clean, Wordfence was the only account, and the flaw was CVSS 5.4. Wordfence's 2026-12-09 revision and the vendor's own incident notice superseded all four. Updated.
- **One late-coverage item recovered:** Ivanti IT Service Management CVE-2026-126124 (unauthenticated deserialization, CVSS 10.0) and Virtual Traffic Manager CVE-2026-141275. The 12-10 and 12-11 fires dropped it pending a KEV listing, an Ivanti statement or a PoC. A honeypot's recorded exploit attempt and NCSC.ch's hub advisory clear PD-11. Published as a new `high` entry.
- **One missed development recovered:** Bedag's status of 12 December never reached the Bedag entry, which cited only press relays (section 4). Recovered as an update record.
- **The publisher-revision gap held.** Three of the seven revisions sat on pages outside the revision watch's patterns, as did the hol.org page behind the recovered Ivanti item; this commit extends the patterns (section 5).

## 3. Findings — false or erroneous published intelligence

### In-scope entries (truth passes)

| Entry | Verdict | Defect | Ground truth | Fix (record) |
|---|---|---|---|---|
| 2026-08-15 DGFiP intrusion | factual-error | "no malware"; uncited Education Ministry and Żabka analogies; three-case detection claim; sourcing note over its bound | CNIL (spyware on agents' personal computers); ANSSI via The Hacker News (infostealers) | `correction` 2026-12-13T15:10:11Z |
| 2026-12-07 ExtendThemes feeds | factual-error | stale fix status, feed status, sole-account claim and CVSS 5.4 | Wordfence revision of 2026-12-09 (CVSS 4.7, fixes for Kubio, One Page Express Companion and iConvert), ExtendThemes incident notice (exposure 5 December 20:25 UTC to 7 December 14:18 UTC) | `update` 2026-12-13T15:28:04Z |
| 2026-10-13 Danfoss | imprecision | not yet reporting the DSA-2026-12-02 revision of 2026-11-30 (CVE-2026-127057 exploited) or CERT-FR's closed alert; title scope | Danfoss DSA-2026-12-02 rev. 2026-11-30; CERT-FR ALE-012 closing version 2026-12-01 | `update` 2026-12-13T15:06:49Z |
| 2026-11-02 Xerox Fiery | imprecision | cited XRX26-016 versions of 2026-10-28 and 2026-11-03 no longer published | XRX26-016 version of 2026-11-06 | `correction` 2026-12-13T15:08:04Z |
| 2026-11-29 Booba | imprecision | "in exactly one case" | relayed report: "in at least one case" | `correction` 2026-12-13T15:08:27Z |
| 2026-10-09 Publica | imprecision | data-outflow status superseded; analysis over its bound | Publica's data analysis of 2026-12-07; BPK of 2026-12-10 | `update` 2026-12-13T15:12:36Z (analysis 550/550) |
| 2026-10-22 ARTEX / Storm-0940 | imprecision (low) | sourcing note said Wiz states the Storm-0940 overlap without naming how | Wiz's indicator table attributes three addresses to Storm-0940 per Microsoft | internal `improvement` |
| 2026-11-10 N-able 33 flaws | imprecision | Rapid7's remediation and affected range called unconfirmed | Rapid7 revision of 2026-12-07: Hotfix 5 (2026.4.1.57) remediates CVE-2026-125958; N-able's 2026-12-02 answer that CVE-2026-129271 is distinct | `correction` 2026-12-13T15:17:19Z |
| 2026-11-18 Java4Shell | imprecision | Splunk fix 26.7.4; "dozens" of Fortinet products; Broadcom and Citrix lists stale | Splunk rev. 2026-12-10 (26.7.2); Fortinet: seven under investigation; Broadcom added Data Center Security Manager 2026-12-10; Citrix Scout not impacted 2026-12-09 | `correction` 2026-12-13T15:18:45Z |
| 2026-12-10 Linux BPF | imprecision (low) | impact unstated | CISA KEV entry states local privilege escalation to root | `improvement` 2026-12-13T15:19:34Z |
| 2026-12-10 NemesIIS | imprecision | sourcing note rested ransomware on Unit 42 alone | Huntress update #8 (ransomware on Windows Server 2012 R2) | `update` 2026-12-13T15:22:34Z (with G1#4, G3#1, G3#2) |
| 2026-12-01 CODESYS | imprecision | device named; scan counts superseded | Limes' revised pages (OEM PLC unnamed; 1,287 controllers in 44 countries) | `correction` 2026-12-13T15:23:22Z |
| 2026-12-12 Jira DC | imprecision | Jira Service Management DC omitted | Atlassian bulletin (JSDSERVER-16937, -16938) | `correction` 2026-12-13T15:24:24Z |
| 2026-12-10 F5 BIG-IP APM | imprecision | exploitation dated 2026-12-09 | EUVD record, updated after filing: from 2024-12-05 | `correction` 2026-12-13T15:24:53Z |
| 2026-11-25 GreyNoise GT13 | imprecision | "at least" hedge on the wrong count; KEV listing of CVE-2026-61500 missing | GreyNoise (at least 22 organisations, 24 servers); CISA KEV 2026-11-30 | `correction` 2026-12-13T15:25:37Z |
| 2026-12-12 Magnolia | imprecision | 6.4.12-sp2 framed as this CVE's fix | Magnolia release notes: 6.4.12 already carries the 6.4.11-sp1 mail-template change | `correction` 2026-12-13T15:26:34Z |
| 2026-12-07 Exchange OWA | imprecision (low) | "revised again on 2026-12-08" | declined, see resolved false alarms | none |

Length-only trims (internal `improvement`, v4.101): Gambit (analysis 1,084/1,100) and Zimbra CVE-2026-73570 (857 to 547 of 550 words; the Hacker News source and evidence records that carried only a cut claim went with it).

### KEV tags and the fixes they pulled into scope

The store-wide KEV check listed 22 KEV-listed CVEs on 21 entries that said exploited without `cisa-kev`. Twenty entries got a `kev-tag` record (GreyNoise took its tag inside its correction). A record brings the whole entry under today's gate, so ten of them needed small fixes inside the same record: Balbooa (rating, `techniques[]`, a pipeline-narration clause, an action restating the body), MassTraction and Adobe Commerce and the third N-able chain (sourcing notes over their bound), CitrixBleed 2 (actions restating the body), Rapid7 WebDAV and Lazarus and StyleSmuggler (the Triage line moved before the takeaway), LiteLLM and StyleSmuggler and the N-able chain (self-references to the store or the entry), and JFrog (the immediate action names each branch's fixed build; the IONIX source date set to its publication date, 2026-08-28). The closing verifier then found wrong or uncited text on three of them, whose records became reader-facing corrections: Balbooa's changelog does name the CVE and 2.4.3.4 is now the minimum safe version, no Adobe Commerce source mentions payment data, and OffSeq lists public proofs of concept for the third N-able chain. TYPO3 and MONAI lost their uncited scores inside their internal records. The tag alone rested on no cited page that names the listing, so this fire added CISA's catalogue feed to 20 of the 21 tagged entries inside the same record (macOS already cited it), mostly with the listing's title as an evidence quote (section 5, item 6).

### Resolved false alarms

- **N-able "must upgrade their own servers"** (TD): the Hotfix 2 release notes say both "should upgrade their servers as soon as possible" and, under the on-premises heading, "On-premises customers must upgrade their own servers and must also upgrade their Agents and Probes." The entry's wording stands.
- **Exchange "revised again on 2026-12-08"** (TE, low confidence): the page now shows "Updated Dec 10, 2026, Version 10.0" and only the "Update December 7" note, but the 12-10 fire's verifier read it fresh as "Updated Dec 08, 2026, Version 9.0" (`work/2026-12-10T0355Z-intel/verification.iter5.s4.findings.yaml`). The 12-08 revision existed.
- **NemesIIS KEV-CONTRADICTED** (`kev_window_diff.py`): a tool false positive. The test read "not in KEV" across a whole paragraph that also reports the listing. Fixed in this commit (section 7).

### Root causes

- **Publisher revisions after the last record** (7 of 17). Three sat on pages the revision watch did not cover: Rapid7's `ve-` post (N-able), Limes' CVE-named pages (CODESYS), and Wordfence's post and Kubio's incident notice (ExtendThemes); hol.org's CVE page behind the recovered Ivanti item was outside them too. Danfoss DSA-2026-12-02 matched the watch's patterns but no snapshot held it before 2026-12-10, when it was first read after its 11-30 revision; the cause is not established.
- **Hedge placement and restated text** (Booba, GreyNoise, Magnolia): a hedge or condition fixed on one surface and not on the others. This is the fix-sweep class v4.121 adds.
- **Old entries meeting today's gate** (the KEV tags): expected and fixed in place, not a fire defect.

### Minor imprecisions without a record

- The 2026-11-11 record summary on N-able and the earlier records on DGFiP narrate the entry's own earlier text. Record summaries are append-only, so they stay; the next record on each entry states current fact only.

## 4. Findings — missing or incomplete coverage

### Recovered

- **New entry:** Ivanti ITSM CVE-2026-126124 and vTM CVE-2026-141275 (G1#1), `high`, Admiralty A/2, six CVEs. Late coverage: the 12-10 and 12-11 fires dropped it pending a KEV listing, an Ivanti statement or a PoC; the Previdian honeypot attempt and the NCSC.ch hub advisory clear PD-11.
- **Update records:** Siemens SSA-774070 and Infrawatch's and Acronis' counts on NemesIIS (G1#4, G3#1, G3#2); nginx 1.31.11 and 1.30.9 and AhnLab's trace mapping on nginx2root (G1#5, G3#3); SAP note 3854530 on the Brotli entry (G1#6); the ExtendThemes vendor notice and fixes (G3#4); Bedag's statuses of 12 and 13 December on the Bedag entry (G2#1). The 12 December status lay in the 12-13T0356Z fire's window and is a miss: the entry cited only press relays, so the revision watch had no first-party page to follow; the update adds Bedag's incident page. The 13 December status falls in the unswept tail (unswept stretch 2026-12-13T03:56Z to 14:06Z) and ships with it because a confirmed incident at a cantonal IT provider clears the critical/high bar.

### Correctly droppable

- **G1#2 Drupal Webform:** no exploitation; the anonymous stored XSS needs an administrator to view it and the code execution needs a login.
- **G1#3 Linux Use-After-Rebirth:** local only, PoC but no exploitation.
- **G1#7 F5 AI Guardrails and Red Team (KEV):** F5 states exploitation, but the flaw needs high-level administrative access and a non-default setting; the F5 APM entry mentions it.
- **G1#8 WhatsApp for Android (KEV):** information disclosure (device IP through ad-reply URL validation) in a consumer app, used in a scam campaign; no defender action beyond the app update.
- **G1#9 to G1#28:** vendor releases without exploitation or a public PoC (Craft CMS, WatchGuard, Webmin, PaperCut, FortiMail family, the December Patch Tuesday remainder, Entra Connect, AD FS, ColdFusion, Exim, Samba, Unbound, Web Help Desk, SAP Patch Day, ZITADEL, FortiAuthenticator, FortiOS web mode, WhatsUp Gold, ONLYOFFICE) and one single-aggregator exploitation claim (VirtueMart). Each returned with its reopen condition.
- **G2#2 Gironde Numérique and Mégalis Bretagne:** no vector; the 12-06 drop stands.
- **G2#3 to G2#18:** neighbour-country public bodies with no vector, actor or data statement (CHU de Bordeaux, ASL 2 Savonese, South Tyrol, Alsbach-Hähnlein, the French Health and Labour ministries' hosting platform, attack detected 6 December), Swiss private-sector incidents without a public-sector link (Rhätische Bahn's partner booking platform, where public ownership is in no in-window source, as the 12-11 fire found; Mobiliar; Helsana), policy steps without a defender action, the DG Trésor register delta and the EU sanctions on the Danfoss attacks, and the backlog's Swiss wastewater plant (operator still withheld).
- **G3#5 Emperador:** the 12-10 fire's drop stands. **G3#6 to G3#15:** research without a constituency nexus or a new defender action, each with its reopen condition.

### Unswept

- G2#15 UK Atomic Energy Authority (13 December) falls in the unswept tail; left to the next intel fire.

### Not attempted

- G2 did not read `apa-ots`, `bfv-verfassungsschutz-de`, `lab52`, `prodaft` or `ico-uk`. `ico-uk`'s sitemap answers HTTP 500 and its listing loads client-side (section 10).

## 5. Findings — systemic / operational

1. **Revision watch (fix-effectiveness of the 2026-12-06 pattern extension).** The truth passes still found seven publisher revisions no fire had recorded (section 3). Three sat on pages outside the watch's patterns, and the hol.org page behind the recovered Ivanti item was outside them too. `WATCH_RE` now covers Rapid7's `ve-` and `etr-` posts, `/security-incident` notices and pages whose last path segment names a CVE: about 30 more watched URLs over three weeks of entries (126 to 156). The watch also drowned its signal in EPSS churn: 25 of the 84 changed-page leads of the 12-10 to 12-13 fires were EUVD records whose every added line carries the daily EPSS score (4, 1, 11 and 9 per fire). Snapshots at `norm` 5 compare the score as a placeholder, so an exploitation-date change still shows. Danfoss DSA-2026-12-02 matched the patterns but appeared in no snapshot before 2026-12-10; the cause is not established, and an activity-bound change was tried and reverted as unevidenced. One revision the watch did surface went unrecorded: Synology SA-26:20's DSM 6.2 fix of 2026-12-09 reached the 12-10 fire's S1 slice as a revision lead; the closing verifier found it, and the nginx entry's record now carries it.
2. **Verifier loops.** 6 loops in the window, 0 ended on a confirmed CLEAN, 3 on an early exit with a CLEAN fix-check, 3 on NEEDS_FIXES; 6.0 iterations per fire. The 12-10, 12-11 and 12-12 fires ran 7, 8 and 8 iterations. Their retros and remediation files show the same pattern from the third pass on: the class just fixed, found again on the next entry or on a surface restating the fixed text. v4.121 makes a named class a sweep across the fire (section 7). All 7 fixes made after a last verifier pass held under the truth passes.
3. **Critical bar (fix-effectiveness of v4.95).** 6 `critical` entries in the window against none from 2026-10-21 to the 12-06 audit. The 2026-12-07 operator directive (Exchange OWA stays `high`) holds.
4. **Length bound (fix-effectiveness of v4.101's internal trim).** Used twice (Gambit, Zimbra), and Publica and DGFiP are back within bound through their records. Still over, of the three entries the 2026-12-06 report carried and the entries this fire's records touched: Zammad 1,021/550, eMudhra 878/550, AhsayCBS 599/550, and five older entries whose records this fire limited to KEV tags and one-clause fixes (macOS Screen Sharing 673/550, Gunra 1,254/1,100, Lazarus 1,220/1,100, LiteLLM 1,220/1,100, StyleSmuggler 1,361/1,100). Store-wide the gate's count finds 19 entries of October to December over their bound; the other 16 had no record from this fire.
5. **Window composition.** 26 entries filed in the window: critical 6, high 5, notable 13, routine 2. `actions[]` empty on 38%, none with three or more. Ratings A2 11, B2 8, A1 3, B3 3, C3 1. 3.0 techniques per entry. No CVE-sharing pair without a link, no unkeyed actor designation (`coverage_lookup.py unkeyed`: 0), no expired backlog hold. NemesIIS carries four update records in three days (11 to 13 December), each with a new fact.
6. **KEV tagging.** The store-wide check found 22 KEV-listed CVEs on entries that said exploited without `cisa-kev`, the oldest listed in January 2025. All are tagged now; the check runs in every audit, and fires tag through `entry_record.py kev-tag` (v4.88). The tool wrote the status without a citation, so this fire added CISA's catalogue feed to 20 of the 21 tagged entries (macOS already cited it), and `kev-tag` cites it itself from this commit (section 7).
7. **Sources.** Essential records no window entry cites: `cert-pl` (feed current, nothing relevant), `watchtowr` (no post since 2026-11-05), `fortinet-psirt` (its `url` named a host that no longer serves the PSIRT listing; fixed to `fortiguard.fortinet.com/psirt`). `lab52` and `bfv-verfassungsschutz-de` read again (bridge, relevant content). `ico-uk`'s sitemap answers HTTP 500 and its listing loads client-side: a coverage gap (section 10). Notes added on `cert-pl`, `watchtowr`, `cyberattaque-org` (WebFetch reads it, items of 12-12 and 12-13), `horizon3-ai` (WebFetch reads it, every CVE covered) and `ico-uk`. The `redhat-product-security-cve` health command now reads a 14-day span, which returns items. The jina reader pool is exhausted, a normal state the ladder works through.
8. **Gate and tools.** `check_run.py` counted an internal record that only moved paragraphs as a rewrite (Balbooa, Rapid7 WebDAV, Lazarus, the N-able chain and StyleSmuggler moved their Triage line) and read Publica's suffixless PDF link as HTML; `claim_ledger.py` broke on claim text with binary or YAML-special characters; `kev_window_diff.py` read "not in KEV" across a paragraph (the NemesIIS false positive); `run_record.py` dropped the MENTION-ONLY rows from its KEV count; `state_edit.py source-add` accepted a `fetch_method` the schema refuses. All fixed with tests (section 7).
9. **Telemetry.** Measured cost per intel fire: $14.60 (12-07), $68.73 (12-10), $73.57 (12-11), $62.83 (12-12), $23.06 (12-13); the three 7-to-8-iteration loops carry most of it.
10. **Session discipline.** One guard #8 slip: the main agent ran two `redhat-cve` fetches while sub-agents were running. ATT&CK pin up to date: local v20.1 == upstream latest v20.1.
11. **Warning sweep.** Phase 0 `check_run.py --all`: 31 pass · 0 warn · 0 fail · 30 acknowledged. No acknowledgment added or removed. `site/build.py` emits no self-check warning.

## 6. Priority calibration

Not due: the December calibration is in the 2026-12-06 report.

## 7. Fixes shipped in this commit

- **Prompt v4.121** (`prompts/cti-run.md` Phase 5.7, banners of `cti-run.md` and `quality-audit.md`, `prompts/CHANGELOG.md`): fix-sweep item (6), a finding that names a class is swept across every new and updated entry of the fire and every surface restating the fixed text in the same round, a hedge, condition or label restored everywhere it is restated; item (7), a label a fix writes occurs on the cited page.
- **`tools/revision_watch.py`:** `norm` 5 (EPSS placeholder) and the `WATCH_RE` extension. Tests: `test_an_euvd_epss_move_is_no_revision_but_an_exploitation_date_is`, `test_in_place_advisories_beyond_the_living_pattern_are_watched` (25 of 25).
- **`tools/check_run.py`:** shared paragraphs drop out of an internal record's word count; a cached PDF extraction marks its URL as a PDF; an inline citation's date passes when it matches any of the `sources[]` records for its page (CERT-FR's dated alert versions on Danfoss), not only the last. Tests: `test_internal_record_may_reorder_paragraphs`, `test_a_suffixless_pdf_with_a_pdf_cache_counts_as_pdf`, `test_a_label_matching_any_dated_version_of_a_page_passes` (45 of 45).
- **`tools/kev_window_diff.py`:** sentence-scoped "not in KEV"; the KEV-added test matches "flags" and "marks" (4 of 4).
- **`tools/claim_ledger.py`:** escaping of binary and YAML-special claim text (26 of 26).
- **`tools/entry_record.py`:** `kev-tag` cites CISA's catalogue feed, a `sources[]` record and each listing's title as an evidence quote, in the same record (16 of 16, `test_kev_tag_cites_the_catalogue_feed`); `CLAUDE.md`, `docs/architecture.md` and `prompts/cti-run.md` PD-13 describe it.
- **`tools/fetch_source.py`:** `extract` on an NCSC.ch security-hub post URL reads the post's API record instead of the single-page app's dashboard, which a verifier's read had left in the run cache as the Ivanti entry's NCSC-CH page (56 of 56, `test_a_security_hub_post_url_reads_the_post_record`).
- **`tools/run_record.py`:** `not_covered_rows` in the KEV facts (19 of 19).
- **`tools/state_edit.py`:** `source-add` refuses an unknown `fetch_method` (11 of 11).
- **`sources/sources.json`:** the `fortinet-psirt` URL, the `redhat-product-security-cve` health command, and the notes in section 5 item 7.
- **`entities/registry.yaml`:** `product:broadcom-data-center-security-manager`, `malware:winwatchdog`; aliases "Ivanti IT Service Management" and "Ivanti ITSM" on `product:ivanti-neurons-for-itsm`.
- **Entries:** one new entry and 41 records (sections 3 and 4 and the facts line).
- **Warning ledger:** unchanged.

## 8. Run retrospectives

26 suggestions from four retros (12-10, 12-11, 12-12, 12-13), all decided (`retros/dispositions/2026-12-13T1406Z-audit.yaml`). Most suggestions target `prompts/cti-run.md` (6) and `tools/claim_ledger.py` (5).

| Decision | Suggestions | Evidence and reason |
|---|---|---|
| adopted (v4.121) | 12-10#R1, 12-11#R3, 12-12#R1 | the class-sweep rule (section 7); 12-11#R3's "decided" list already exists as `claim_ledger.py --notes-file` |
| adopted | 12-10#R3, 12-13#R5, 12-13#R6 | `run_record.py` KEV count, the `redhat-product-security-cve` health command, `state_edit.py` `fetch_method` check |
| rejected | 12-13#R3 | already the rule (Phase 4 Dates, "as of <date>"; Phase 5.7, a fix tied to a living page reads its change log) |
| rejected | 12-13#R7, 12-11#R5 | an updated entry's untouched analysis is the audit's truth-pass scope; storing every advisory body in the snapshot grows the repository for a rare case |
| deferred | 12-13#R8 | not reproduced: the fire's call re-run by the audit (24 h window, zero additions) exited 0 |
| deferred | 12-12#R4, 12-11#R2, 12-10#R7, 12-12#R2, 12-13#R4, 12-10#R2, 12-10#R5, 12-11#R6, 12-11#R1, 12-12#R3, 12-10#R4, 12-10#R6, 12-11#R4, 12-13#R1, 12-13#R2, 12-12#R5 | each with its reopen condition in the dispositions file; three ledger proposals (12-12#R2, 12-13#R4, 12-10#R2) wait on whether v4.121's sweep removes the findings they target |

## 9. Recommendations (operator decisions, not shipped)

1. **Over-length entries** (carried, recommendation 3 of 2026-12-06): **closed, adopted** as v4.101's internal trim, used twice this week. The remaining over-length entries are a watch item.
2. **Non-adversarial items** (carried from 2026-10-11): carried, no new evidence this week.
3. **Restate the `critical` bar** (2026-12-06 recommendation 6): **closed.** Adopted in v4.95; 6 `critical` entries this week.

## 10. Watch items

- **Publisher revisions** (carried): 7 of 17 non-clean entries this week. Resolution: a week in which the truth passes find no revision the fires missed, measured after this commit's pattern extension.
- **Danfoss watch miss** (new): DSA-2026-12-02 matched the patterns but no snapshot held it before 2026-12-10. Resolution: a measured cause, or no repeat in the next two weeks.
- **Verifier loops** (carried): 0 of 6 ended on a confirmed CLEAN. Resolution: two weeks with most loops ending on a confirmed CLEAN or a CLEAN fix-check, measured on v4.121.
- **Over-length entries** (carried): the eight listed in section 5 item 4. Resolution: each trimmed by a record (an internal trim when nothing else changes).
- **CVSS scores no cited page prints** (closed this fire): TYPO3's ten scores (its advisories publish CVSS 4.0 vectors only) and MONAI Label CVE-2026-133968 (the GitHub advisory says only "Critical") were set to null.
- **`ico-uk` outage** (new): sitemap HTTP 500, listing client-rendered. Resolution: a working recipe, or the next audit demotes it.
- **`lab52` and `bfv-verfassungsschutz-de` outages** (closed): both read again.
- **Abacus Research AG** (new): AI-supported attack on the Swiss ERP vendor whose software 6 cantons and 700 cities and municipalities use, per its own flyer; ERP and customer systems unaffected so far. Resolution: a report that ERP, customer data or a vector is affected, or a public body naming itself affected.
- **Swiss wastewater plant** (carried backlog row): held to 2026-12-21. Resolution: the operator named as a public body.
- **Unswept tail** (new): UK Atomic Energy Authority (13 December), left to the next intel fire.
- **AIM Consulting SA** (closed): the backlog row was struck by a fire with its reopen condition.
- **Append-only record summaries** (settled): the earlier records on DGFiP and N-able narrate the entry's own text; no action.
- **N-able `actions[0]`** (closed): the TD truth pass read the entry whole and raised nothing on it.
- **Version effect** (closed): four of the week's five fires ran v4.120; this report measures them.
