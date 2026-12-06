# Quality audit — 2026-12-06

**Run record:** [runs/2026-12-06/2026-12-06T1406Z-audit.md](../../runs/2026-12-06/2026-12-06T1406Z-audit.md) · **Prompt:** v4.81 · **Window:** 2026-11-29T14:06Z → 2026-12-06T14:06Z (the trailing week since the 2026-11-29 audit, 168 h gap)

- Facts (generated): 0 new entries (none) · 23 changelog records on 23 existing entries (correction 4, improvement 7, update 12; 7 internal) · 4 registry keys added · cves_seen +1 new, 0 bumped · KEV window 6 addition(s), 0 not covered · 1 open backlog row (AIM Consulting SA held to 2026-12-12) · probe of 317 sources: baseline 5, failed 3, new 86 (89 items), partial 10, quiet 207 (196 left out of the slices), stale-feed 6 · re-sweep items G1 27 (26 borderline), G2 16 (15 borderline), G3 13 (10 borderline) · truth passes 43 entries (clean 31, factual-error 2, imprecision 10) · fixes after a last verifier pass 42 (held 41, new-defect 1).

## 1. Method

Scheduled weekly audit, claimed on `main` before the first spawn (`work/2026-12-06T1406Z-audit/audit.claim`, base `08fbd88`).

- **Scope:** 43 entries with activity from the week's intel fires, each read whole. 24 of them are filed under dates from 2026-11-29 on, and 19 are older entries the fires updated.
- **Out of scope (v4.22):** 23 entries whose only in-window activity is records of the 2026-11-29 audit, which its own verifier loop checked.
- **Truth passes:** TA to TE (Sonnet `cti-research`), 1,433 claims in all (TA 336, TB 333, TC 290, TD 242, TE 232), every claim answered (`work/2026-12-06T1406Z-audit/truth-T{A..E}.yaml`). Each pass also re-read the fixes made after its fires' last verifier pass (step 6a): 42 leads, 41 held, 1 new defect (the Shibboleth hunt, section 3).
- **Cited-page pre-pass:** `page-checks.txt` raised 17 WARNs over the window, all resolved: the Cacti quote, the SAP tagesschau page, Brotli NX-OS 9.3.19, vCenter 9.0.2.0300, twelve F5 affected-range rows and the N-able page date (section 3).
- **Coverage re-sweeps:** G1 (vulnerabilities), G2 (incidents, home region and policy) and G3 (research blogs), one spawn each, 56 items returned.
- **KEV window:** 6 additions, all covered (TYPO3 CVE-2026-125160, Rejetto HFS CVE-2026-61500, Acronis CVE-2026-87887, Azure APIM CVE-2026-139934, PingIDM CVE-2026-80325 and CVE-2026-80326). No COVERED-STALE or RANSOMWARE row, but the Azure APIM entry did not yet carry its 2026-12-04 KEV listing; the closing loop's first pass found it and this fire's improvement record now cites CISA's alert.
- **Page reads:** the run's shared cache holds 893 page bodies (1,320 manifest rows) from the truth passes, the re-sweeps and the main agent's confirm-before-reverse reads.
- **Budget:** 17 of 20 spawns: 5 truth passes, 3 re-sweeps and 9 verifier passes, about 2.6 M sub-agent tokens (`work/2026-12-06T1406Z-audit/budget.tsv`).
- **Closing verifier loop:** 5 iterations. The first pass (two shards) returned NEEDS_FIXES with 15 findings, among them the Shibboleth CVE and the Azure APIM KEV listing. The post-fix pass found 8 truth defects, four of them counts in this report and four on entries (Java4Shell, Mitel, nginx2root, CyberAv3ngers). The next post-fix pass was CLEAN. The confirmation pass found one defect, the Cacti affected range, and the fix-check pass over that fix was CLEAN. Published on that early exit with residual 0.

## 2. Verdict

**31 of 43 entries clean, 10 with imprecisions only, 2 with factual errors.** The two factual errors and most of the imprecisions (8 of the 12 non-clean entries) are publisher revisions that landed after the entry's last record. No entry asserted something its source said at the time it was written and later took back by mistake, and no IOC, fabricated quote or unsourced attribution was found.

- **The two factual errors** were both right when written and went stale through vendor revisions:
  - **nginx2root** listed Cisco UCS Director as affected and called exploitation unreported. Cisco's advisory v1.9 (2026-12-03) moves UCS Director to not affected and adds Intersight, and Singapore's CSA says CVE-2026-123007 is reportedly being actively exploited without naming a source.
  - **Java4Shell** said Oracle credits two reporters and listed the Citrix Linux VDA as affected. Oracle's Rev 2 (2026-12-04) credits four, and Citrix now lists the Linux VDA as not impacted.
- **The week's coverage held.** All six KEV additions are covered, the three re-sweeps recovered three developments on covered findings (Cisco phpAfterShell, Huntback's Zimbra botnet module, BACS's twelve AI-agent reports) and no new finding.
- **The pipeline's weak point is still publisher revisions.** The revision watch caught two of the week's revised pages and the fire set them aside as churn, and six more sat on pages its patterns did not watch. Both gaps are fixed in this commit (section 5).

## 3. Findings — false or erroneous published intelligence

Every finding below that reverses or weakens a published claim was re-read against the cited passage before it was applied (Phase 4, confirm before you reverse). Records were written with `tools/entry_record.py`, one per entry.

### In-scope entries (truth passes)

| Entry | Defect | Ground truth | Fix |
|---|---|---|---|
| 2026-11-19 nginx2root | UCS Director listed as affected; exploitation called unreported; Veeam KB labelled with its modification date | Cisco v1.9 (2026-12-03): UCS Director not affected, Intersight added; CSA Singapore: CVE-2026-123007 reportedly exploited, no source named; Veeam KB4976 published 2026-11-20 | `update` (exploitation now "unconfirmed", product list, KB date) |
| 2026-11-18 Java4Shell | Two Oracle reporters; Citrix Linux VDA affected; a Tenable passage dated to the wrong revision | Oracle CSPU Rev 2 (2026-12-04): four reporters; Citrix: Linux VDA not impacted, distro OpenJDK plus a ctxjproxy restart; Keycloak's interim option came with Tenable's update of 2026-11-18 | `update` |
| 2026-10-02 Cisco Catalyst SD-WAN Manager CVE-2026-76504 | Cited Live Protect guide now 404 on every transport; main analysis over the bound after the edit | Cisco's shield release notes (read 2026-12-06): shields for 20.18.3, 20.18.3.1, 20.18.4 and 26.1.2, none for 20.15 and earlier | `correction` with section; main analysis trimmed to 546 words |
| 2026-12-02 Shibboleth SP / OpenSAML-C | SWITCH guide given a "metadata date" of 2026-11-30 and paraphrased as "Swiss AAI federation"; the ECP-request hunt placed under the FAQ citation as if published | The SWITCH page carries no date and says "operated in the AAI"; the FAQ gives endpoint paths and says abuse shows in web access logs, the hunt is the entry's inference; ENISA's EUVD of 2026-12-06 ties the flaw to CVE-2026-145755, CVSS 4.0 9.1 (found by the closing loop's first pass) | `correction` with section; the hunt is now marked as an inference and the CVE row added (cves_seen +1) |
| 2026-12-01 Unit 42 CyberAv3ngers TGR-STA-1128 | Siemens quoted as pointing to misconfiguration, dropping its hedge | Siemens via Unit 42: attackers exploit *potential* misconfigurations or insecure operations | `correction` with section |
| 2026-11-10 N-able N-central | Hotfix 3 named as the target after Hotfix 4 shipped; a Tenable page date; two Tenable-sourced clauses (one low confidence) | N-able Hotfix 4 (2026.4.1.40, 2026-11-20); N-able on 2026-12-02: CVE-2026-125958 distinct from CVE-2026-129271, fix in Hotfix 5 | `update` (actions moved to Hotfix 4, clauses re-cited or dropped) |
| 2026-11-18 Mitel MiCollab MISA-2026-0012 | CERT-FR alert described at its first version; an evidence quote not contiguous on the page | CERT-FR ALE-018 revised 2026-12-03, adds MISA-2026-0015 and the suspicion of an automated agent | `update` (also removes two attacker-named files, section 5 item 6) |
| 2026-10-28 DeadTag | The WhatsApp link to Coruna and DarkSword rested on THN's own reading | THN's revision of 2026-12-05: a WhatsApp spokesperson confirmed it on background | `update` |
| 2026-12-02 vBulletin2Shell | "No source states exploitation" | VulnCheck's page now lists CVE-2026-137330 in VulnCheck KEV without naming a report; CISA's catalogue of 2026-12-04 does not | `update`; priority stays `notable` (no exploitation report, no constituency deployment) |
| 2026-12-01 CODESYS Control CVE-2026-127148 | "No public exploit code" | Ostorlab's revision of 2026-12-05: two public PoC repositories (2026-12-01 and 2026-12-04), still no exploitation or KEV listing | `update`; TE's low-confidence F16 to raise the priority declined (no exploitation, no constituency deployment), `notable` stays |
| 2026-11-24 Azure APIM Classic | Affected scope stated without Microsoft's bound | SecurityWeek on Microsoft's notice: Classic-tier instances not following the documented security guidance, v2 tiers unaffected; CISA added CVE-2026-139934 to KEV on 2026-12-04 (found by the closing loop's first pass) | `improvement` with section |
| 2026-11-27 nfs2root | ENISA EUVD record labelled with its update date (low confidence) | EUVD published 2026-11-19; the prose already names the 2026-11-28 update | `improvement`, internal |

### Carried leads and the cited-page pre-pass (out of scope or earlier weeks)

| Entry | Defect | Ground truth | Fix |
|---|---|---|---|
| 2026-11-28 Cacti 4HTTP2ROOT | Evidence quoted Previdian's superseded wording | Previdian revised 2026-12-01: 1,841 attempts from 111 addresses, 27 to 30 November, no success confirmed; 1.2.32 not released | `update`; main analysis trimmed to 548 words |
| 2026-11-07 Brotli / Cisco | NX-OS 9.3.19 named as a fixed release | Cisco v1.16 (2026-12-03) re-dates the NX-OS fixes (10.3.11, 10.5.7, 10.7.1 in December, 10.6.5 in January, 10.4.9 in February) and drops 9.3.19 | `update` |
| 2026-10-13 Danfoss supermarket attack | Sourcing note said Midnight Blue's metadata carries 2026-11-07 | The page prints only "November 2026"; 2026-11-11 is BSI's date | `correction`, internal |
| 2026-11-24 F5 BIG-IP TMM overflows | Twelve `cves[]` affected ranges read as three single releases | F5's CVE records and the body: the 21.1.x, 17.5.x and 17.1.x branches | `improvement`, internal |
| 2026-11-20 vCenter CVE-2026-123890 | The upgrade action's fixed build 9.0.2.0300 had no cited source | Broadcom VMSA-2026-0011 response matrix | `improvement`, internal (source added) |
| 2026-11-28 SAP GitHub intrusion | The tagesschau.de dpa report now serves a section landing page | The same dpa text on ChannelPartner (2026-11-27) carries every quoted sentence | `improvement`, internal (citations re-pointed) |
| 2026-11-17 OptimJack | `evidence[]` quoted the superseded 07:51 to 22:24 window (carried from 2026-11-29) | Optimizely's update of 2026-11-25 dates exposure from 01:20 UTC to 22:24 UTC | `improvement`, internal |

### Root causes

- **Publisher revisions (8 of 12 non-clean in-scope entries, plus Cacti and Brotli).** Each revised page was traced to why the revision watch did not surface it:
  - Cisco's nginx v1.9 and node-js v1.16 rows reached `slice.S1.md` on 2026-12-04 and S1 ledgered them as churn, because the watch printed the changed text without the advisory's own revision note. Fixed: `revision_watch.py` now marks revision-history lines with `!`.
  - Oracle security alerts, Tenable's FAQ, Previdian's write-up, N-able's remediation page, watchTowr's FAQs and CERT-FR alerts did not match `WATCH_RE`. Fixed: the pattern now covers them.
  - Citrix's bulletin is first watched under v4.68, and no fire has run on it yet.
  - VulnCheck's KEV row was seen by the 2026-12-04 fire and dropped as borderline (a judgement call, re-decided here).
  - THN, Ostorlab and Rapid7 revise ordinary articles that no pattern can watch; the weekly truth pass stays the net for those.
- **Dead cited page (Cisco SD-WAN).** Cisco's Live Protect guide now returns 404; nothing watches a two-month-old entry's citations for that. The truth pass is the designed net.
- **Inference cited as source text (Shibboleth hunt).** A fix made after the 2026-12-02 fire's last verifier pass (the early exit) that no verifier re-read; it is the one new defect among the 42 step 6a leads.
- **Dropped hedge (CyberAv3ngers) and unbounded scope (Azure APIM).** Composition slips that the fires' verifiers did not flag. No class fix: each is a single instance.

### Minor imprecisions without a record

- The Mitel 2026-12-02 record's `summary` names two attacker-chosen files. Records are append-only, so it stays; the body and action no longer name them.
- The Mitel entry's `actions[0]` is still one long compound sentence (the 2026-12-02 retro's F18 doubt). It describes one incident-response sequence for one population, so it stays.

## 4. Findings — missing or incomplete coverage

**No new finding was missed.** The three re-sweeps returned 56 items. Three are developments on covered findings, recovered as `update` records; the other 53 fail PD-11 today and are documented below.

### Recovered (update records)

- **G1#5 Cisco phpAfterShell** → [2026-11-20 PHP 8.5.13](../../entries/2026-11-20/php-8-5-13-release-fpm-request-smuggling-session-flaws.md): Cisco's advisory, final on 2026-12-01, lists Expressway and Expressway Select (X15.5.23), URWB and Unified Industrial Wireless Software (26.2.1b, 27.1.1) and Duo Access Gateway (3.3.0) as shipping the affected PHP, with no malicious use known to Cisco.
- **G3#2 Huntback Zimbra botnet module** → [2026-08-20 Zimbra CVE-2026-73570](../../entries/2026-08-20/cve-2026-73570-zimbra-snmp-command-injection-exploited.md): a kit that queued 13,231 mail servers, hides its request in TLS from plain-SMTP sensors and re-targets cleaned but still exposed servers.
- **G2#1 BACS twelve reports** → [2026-11-25 BACS AI-agent attacks](../../entries/2026-11-25/bacs-first-confirmed-ai-agent-attacks-switzerland.md): BACS told Keystone-SDA on 2026-12-06 that it holds twelve reports, several successful, including a postal-sector attack inside a bug-bounty programme; no victim is named.

### Correctly droppable

- **G1 (vulnerabilities), 26 items.**
  - #1 Movable Type CVE-2026-125615: exploitation is vendor-confirmed in Japan, but no source ties the product to the constituency (the 2026-12-02 drop holds; reopen on a European exploitation report or a Swiss deployment).
  - #2 Synology MailPlus (advisory from June, no exploitation), #3 WatchGuard Endpoint Security drivers (session precondition), #4 Veeam KB4948 (the unauthenticated Critical waits on a pending registration), #6 Netfilter conntrack, #7 SimpleSAMLphp (AT:P), #8 Shibboleth IdP and OpenSAML Java (low to moderate impact, no CVE), #9 ManageEngine Applications Manager, #10 Jira path traversal (narrow version window), #11 Visio CVE-2026-112732 (exploitation less likely), #12 GoAnywhere stored XSS (administrator interaction), #13 Tomcat cluster TLS-PSK, #14 Devolutions DEVO-2026-0048, #15 RabbitMQ OAuth2 proxy, #16 ZKTeco BioTime, #17 OpenEMR (single-vendor honeypot, default credentials), #18 Joomla 5.4.12/6.2.2 (Moderate), #19 Drupal contributed modules (theoretical), #20 TYPO3 extension advisories 039 to 048, #21 Mirth Connect default password, #25 Wren:AM, #26 Xen XSA-535: no exploitation, no KEV listing and no mechanic that forces the timeline under PD-11(b).
  - #22 Android, #23 Chrome 158 and #24 Microsoft's early cloud fixes: disposition records for multi-product releases with nothing exploited or customer-actionable beyond what is covered. #27 OpenSSL, Exim and SaltStack: routine-cycle releases.
- **G2 (incidents, home region, policy), 15 items.**
  - #2 Swiss wastewater plant: the operator, location and canton are withheld, so whether it is a public body is unsourced, and the v4.79 floor needs the constituency stated. Reopen on a named public operator.
  - #3 Ticino clinics and #5 Roche: private Swiss organizations with no stated vector (scope call kept under the 2026-12-06 floor decision).
  - #4 AIM Consulting SA: claim-only; the backlog row stays held to 2026-12-12.
  - #6 IONOS, #7 Mixpanel, #15 Bazaarvoice: supplier breaches with no Swiss public customer named.
  - #8 Gironde Numérique, #9 Planet IC (fourth sweep with no new vector), #10 CHU de Bordeaux, #11 Greek GGPS: foreign public bodies without a stated technique or Swiss link.
  - #12 NoName057(16) EU sanction (dated before the window, one relay; the actor now has its registry key), #13 Basel-Stadt cloud VPN decision (outside the window, under appeal), #14 federal critical-infrastructure act parameters (consultation not before 2028), #16 the Publica parliamentary question (no fact until the Federal Council replies).
- **G3 (research), 12 items.** #1 AWS MadPot review and #5 Zscaler IoT/OT report: vendor telemetry statistics without a technique or defender decision for the constituency. #3 JPCERT CJDoor and #4 ESET TZRat: no European or Swiss targeting. #6 Nokia, #7 Sophos healthcare, #8 Kaspersky Q3 and #9 Bitdefender/Cyentia: survey statistics (the flaws Kaspersky names are covered). #10 Sophos API-abuse DFIR guidance (no new fact), #11 SANS ISC Java4Shell negative honeypot result (no change to the advice), #12 CertiK Weight2Shell (research PoC, aggregator-only read), #13 Unit 42 Neural Override (the 2026-12-02 drop holds).

### Resolved false alarms

- **Ghostscript deb13u2 against deb13u3** (raised by the 2026-12-06 fire's retro). Debian's DSA-6516-1 names deb13u2 as the fixed version, which the entry cites; deb13u3 is the current package in the tracker. The entry is right.
- **CODESYS priority** (TE, low confidence): declined, see section 3.

## 5. Findings — systemic / operational

1. **Publisher revisions (carried watch item).** 8 of 12 non-clean in-scope entries, against 10 of 24 last week. Root causes and fixes in section 3: the revision watch now shows each advisory's own revision note and watches six more page families.
2. **Source health.**
   - `eset`: the 2026-11-29 fix did not take. The welivesecurity RSS has been frozen since 2026-11-19 and eset.com/blog/en has no feed, so `rss_url` is cleared and the probe reads the dated listing.
   - `horizon3-ai`: the host answers HTTP 403 to the container on feed and listing, so `fetch_method` is now `webfetch`. The health sweep still floated it, because `_webfetch_reach_wall` accepted only the `ua-blocked` class; it now accepts `client-error` too (test added).
   - `swisspost-cybersecurity`: demoted. Marketing posts only, newest 2026-10-05, no contribution since its June report.
   - `typo3-security-advisories`: the feed failed on both transports in the 2026-12-05 and 12-06 fires, so extension advisories 039 to 048 went untriaged until G1; the note now names the listing page that reads with `extract`.
   - `lab52`: unreachable on every transport since 2026-12-03 (container resets, WebFetch HTTP 503 on 2026-12-06). Kept active, watch item.
   - `bfv-verfassungsschutz-de` still fails in the probe (carried watch item).
3. **Unkeyed actors.** Four entries named an actor without its registry key: Silent Ransom Group (FBI flash, Luna Moth), Storm-2561 (fake WatchGuard VPN site) and NoName057(16) (FIOD arrests). Keys added (`actor:storm-2561`, `actor:noname057-16`; Silent Ransom Group gained the aliases Chatty Spider and Storm-0252), so the names now resolve in `coverage_lookup.py`. The fake WatchGuard entry is linked through an internal record. The other three are unverified legacy entries: a record on them brings them under today's schema (rating, ATT&CK mapping, Defender takeaway), which is the legacy repair the operator ruled out on 2026-12-04, so they stay unlinked and unchanged. `actor:earth-estries` was added with an `overlaps-with` edge to FamousSparrow, as its source states.
4. **Telemetry.**
   - 14 intel fires in the window, eight of them on 2026-12-02. Two published as `main-only` (2026-12-02T1611Z and T1823Z), the other twelve `ok`.
   - Verifier loop: 16 fire(s) with a verifier loop, 4 confirmed CLEAN, 3 early exit(s) with a CLEAN fix-check, 9 ended on NEEDS_FIXES, 0 on an unconfirmed CLEAN, 3.5 iterations per fire.
   - Measured cost per fire $7.96 to $34.77 (six fires with `facts.usage`). The two dearest are 2026-12-04 ($33.90, six verifier iterations) and 2026-12-05 ($34.77, four iterations and five compactions).
   - No fire has yet run on prompt v4.68 or later; the platform review of 2026-12-06 shipped v4.68 to v4.81 after the last fire. Their effect is the next audit's question.
5. **Calibration** (section 6).
6. **PD-3 slip.** The 2026-12-02T1823Z fire kept two attacker-chosen file names (from CERT-FR's indicator list) in the Mitel entry's body and action against a verifier advisory. Removed here: the entry now says CERT-FR lists Windows temp-directory files, two of them named for a memory dump and a registry hive. No class fix: the rule and the verifier check exist, and the fire overrode them once.
7. **Fix effectiveness (2026-11-29 audit).**
   - Orphaned-source WARN: worked; no record this week removed a source's last citation while keeping its row.
   - ESET move: did not take (item 2), fixed again.
   - `rts-info-regions-rss` and `debian-security-tracker` promotions: both are in the week's probes.
   - The ATT&CK pin is current (v20.1, `attack_data.py --check`).

## 6. Priority calibration

First audit of December, so this is the month's calibration (Phase 3b).

- **Store distribution (n = 1,216):** critical 29, high 412 (34%), notable 703, routine 72.
- **November (n = 143):** critical 0, high 30 (21%). **October (n = 117):** critical 5, high 26.
- **Window:** high is 15 of 43 in-scope entries (35%). I re-graded all 15 against the Phase 4 bar and all hold: each is exploited or under attempted exploitation, a home-region campaign, or a default-reachable path with a public exploit (nginx2root's HTTP/2, Shibboleth's default ECP endpoint in SWITCH AAI deployments). Among the 24 entries filed from 2026-11-29 on, 4 are high.
- **Under-alerting at critical.** The last `critical` entry is from 2026-10-21. In November, vCenter CVE-2026-123890 (exploited authentication bypass, GTIG) and Barracuda ESG CVE-2026-116606 met the critical bar on their facts and were filed `high`. Both are weeks old and fully actioned in their text, so a late re-grade would only re-alert a stale item; recommendation 6 asks the operator whether the bar should be restated.
- **Over-alerting at high:** not found. The November share (21%) is below the store's 34%.

## 7. Fixes shipped in this commit

- **Records:** 23 entries carry one record each: 12 updates, 4 corrections (1 internal) and 7 improvements (6 internal), listed in sections 3 and 4 and in the run record's `updated_entry_ids[]`. The sourcing notes of six touched entries (Danfoss, Mitel, BACS, Cacti, Shibboleth, vBulletin2Shell) were cut to the two-sentence bound, inside each entry's record. No new entry; `state/cves_seen.json` gained CVE-2026-145755 (Shibboleth, from ENISA's EUVD).
- **Tool, `tools/revision_watch.py`:**
  - The rendered slice marks a changed line that carries the advisory's own revision note (a version-history row) with `!` (`REVNOTE`), and the instruction text tells the agent such a line is a publisher revision, not churn.
  - `WATCH_RE` also watches Oracle security alerts, FAQ pages (`-faq`, `frequently-asked-questions`), "what we know" and remediation-update pages, and CERT-FR alerts.
  - Snapshot normalisation 4 (`NORM = 4`): reader `Published Time:` headers, cookie banners and `*` versus `-` list markers no longer count as revisions; a snapshot taken under normalisation 3 is still compared the normalisation-3 way.
  - Tests in `tools/test_revision_watch.py` (19 of 19 pass).
- **Tool, `tools/check_run.py`:** two page-check false positives, each with a test in `tools/test_check_run.py` (37 of 37 pass):
  - A version printed with a letter prefix (F5 now prints NGINX Plus as `PLS.37.3.1.1`) counts as on the page; a digit or digit-and-dot before it still makes it a longer number.
  - An Anubis proof-of-work page read through `extract` (a markdown heading under the site's name) or through the reader (its explanation text) is unreadable, not a page that lacks the cited versions. lore.kernel.org serves it to the container, which made nfs2root's fixed kernel versions read as absent.
- **Tool, `tools/source_health.py`:** `_webfetch_reach_wall` treats a `client-error` (403/429) on a `webfetch` record as the same wall as `ua-blocked`, so a host moved to WebFetch no longer floats as `needs-bridge`; test in `tools/test_source_health.py` (20 of 20 pass).
- **Sources (`tools/state_edit.py`):** `eset` (`rss_url` cleared), `horizon3-ai` (`fetch_method: webfetch`), `swisspost-cybersecurity` (demoted), notes on `typo3-security-advisories` and `lab52`. `state/source_health.json` re-swept for the changed records.
- **Registry:** `actor:storm-2561`, `actor:earth-estries` (with an `overlaps-with` edge to FamousSparrow) and `actor:noname057-16` added; Silent Ransom Group aliases Chatty Spider and Storm-0252, and its campaign record's `attributed-to` edge; `product:cisco-intersight` from `sync_products.py`.
- **Warning sweep:** Phase 0 `check_run.py --all` stood at 30 pass · 0 warn · 0 fail · 30 acknowledged. No acknowledgment was added or removed; all 30 rows still silence a live warning. The build emits no self-check warning.
- **No prompt or agent-definition change.**

## 8. Run retrospectives

**No open suggestion** in the window (`retro.py digest --since 2026-11-29`: 0 across the window's retros), so nothing was disposed. The fires' "unsure" items, each decided:

- **2026-12-02T1135Z.**
  - Shibboleth at `high`: holds (default ECP endpoint in SWITCH AAI service providers). The SWITCH date and wording were corrected.
  - pCloud: holds at `routine`; TE found it clean.
  - Movable Type drop: holds (G1#1).
  - BabidiGhost as home of the Belgian supplier breach: holds. The entry keeps the CCB's 143 municipalities and SOCRadar's 82 apart and says neither the CCB nor the VVSG confirms the link.
  - The early exit: the unverified Shibboleth Detection fix was the one defect among the week's 42 re-read late fixes (section 3); the pCloud rewrite was clean.
  - Mitel `actions[0]`: stays (section 3, minor imprecisions).
- **2026-12-02T1325Z.** SAP Enterprise Portal at `high`: holds (KEV, Onapsis sightings). The Accenture report: TE found it clean. The two late wording fixes and the ENISA label: TA returned the SAP entry clean with no finding on them.
- **2026-12-02T1507Z.** Xen Orchestra at `notable`: TD found it clean; holds under PD-11(b). IONOS: G2#6 re-judged it, still droppable (no Swiss customer). The Czech DIA defacement and Apiiro's GitDoor decode were not re-swept; their drops stand.
- **2026-12-02T1611Z.** (1) The Greek government incident: G2#11, droppable (vector unconfirmed by the ministry). (2) The Sophos sibling entry: clean, holds. (3) Living status pages: the printed publication date is right; the revision date goes in the prose, as applied here to the Veeam KB and the EUVD record. (4) The unverified Red Hat and Sophos fixes: TD found the Sophos entry clean. (5) The Zammad Exposure paragraph: Zammad stays over length, recommendation 3.
- **2026-12-02T1823Z.** (1) vBulletin2Shell at `notable`: holds; VulnCheck KEV now lists it, CISA does not (update record). (2) Zimbra at `notable`: TC found it clean; holds. (3) The Mitel file names: removed from body and action here (section 5 item 6).
- **2026-12-02T2049Z.** Veeam Service Provider Console at `notable`: TA found it clean; holds (no first-hand exploitation source, no constituency deployment). The Arctic Wolf update on the Unit 42 entry: TD found the entry clean, and the record stands. GoAnywhere (G1#12) and the other drops: hold.
- **2026-12-02T2329Z.** Devolutions (G1#14) and Visio (G1#11): droppable. TeamCity's entry rests on a precise unauthenticated path and a vendor log check, and TB found it clean. Huntress AD RMS: not re-swept; the drop stands.
- **2026-12-03T0356Z.** (1) The wastewater plant: G2#2, droppable until a public operator is named (the v4.79 floor needs the constituency stated). (2) n0n: not re-swept; the drop stands. (3) Joomla: G1#18, droppable. (4) SoftwareOK at B2: TE found it clean; holds. (5) The fix-check fixes: clean.
- **2026-12-04T0355Z.** (1) Roche and the Ticino clinics: G2#5 and G2#3, droppable. (2) Netfilter: G1#6, droppable. (3) Veeam KB4948: G1#4, droppable. (4) Acquia: not re-swept; the drop stands. (5) TeamCity at `high`: holds in the re-grade (attempted exploitation observed). (6) The Huntress record on the Vaud entry: TD found it clean.
- **2026-12-05T0355Z.** AEM Forms at `notable`: TA found it clean; the audit re-graded highs only, and section 6 covers the class. CODESYS at `notable`: holds (section 3). Confluence at `high`: holds. Infomaniak as `routine`: TE found it clean. ZKTeco (G1#16), ManageEngine (G1#9), Gironde Numérique (G2#8) and OpenEMR (G1#17): droppable. The Chrome P-256 policy and the 18 Zimbra tracker rows: not re-swept; the decisions stand.
- **2026-12-06T0355Z.** Planet IC: G2#9, droppable. IONOS: G2#6, droppable. Ghostscript: resolved false alarm (section 4). Mixpanel: G2#7, droppable. Infomaniak at B: holds; a victim's own status page is first-hand for its own incident.

## 9. Recommendations (operator decisions, not shipped)

1. **A revision re-read for covered advisories** (carried from 2026-11-01): **closed, adopted.** The revision watch runs in every fire's Phase 0, and this audit fixed the two gaps it showed (section 5 item 1). What remains is a watch item.
2. **Unexploited critical vendor bundles** (carried from 2026-10-11): **closed.** Settled by PD-11(b) as worded in v4.26 (`prompts/cti-run.md`); a bundle published or dropped against it is now a calibration finding.
3. **Bring the over-length entries back within the bound** (carried). Still over 550 words: Publica 1,100, Zammad 1,021, eMudhra 878 and AhsayCBS 599. No record type allows a trim that changes nothing for the reader, so a fire cannot do it cleanly. Proposal: allow an internal `improvement` that only shortens the main analysis, with the removed sentences listed in the record's summary.
4. **Legacy repair pace** (carried from 2026-09-30): **closed by the operator's decision of 2026-12-04** (legacy entries stay labelled only).
5. **Non-adversarial items** (carried from 2026-10-11): carried, no new evidence this week.
6. **Restate the `critical` bar** (new). The store has had no `critical` entry since 2026-10-21, while two November entries (vCenter CVE-2026-123890, Barracuda ESG CVE-2026-116606) met it on their facts (section 6). Decide whether fires should be told plainly that an exploited, unauthenticated flaw in widely deployed edge or management infrastructure is `critical` even without a Swiss victim.

The former recommendation 6 (effort settings) is retired under the operator's directive of 2026-12-03 to keep the current effort.

## 10. Watch items

- **Publisher revisions** (carried): 8 of 12 non-clean in-scope entries this week. Resolution: a week in which the fires record the revisions the watch surfaces, measured on v4.68 and later.
- **Over-length entries** (carried): recommendation 3.
- **`lab52` outage** (new): unreachable on every transport since 2026-12-03. Resolution: it reads again, or the next audit demotes it.
- **`bfv-verfassungsschutz-de` outage** (carried): still failing in the probe. Resolution: the feed reads again, or a recipe change.
- **Verifier cap hits** (carried): 9 of the week's 16 loops ended on NEEDS_FIXES. Resolution: two weeks with most loops ending on a confirmed CLEAN or a CLEAN fix-check, or a measured cause.
- **AIM Consulting SA** (carried backlog row): held to 2026-12-12. Resolution: victim, client or press confirmation, or the hold lapses.
- **Swiss wastewater plant** (new): reopen when the operator is named as a public body.
- **Mitel 2026-12-02 record summary** (new, settled): it names two attacker-chosen files and is append-only. No action; recorded so the next audit does not re-raise it.
- **Pre-existing text from last week** (closed): Danfoss and OptimJack fixed here. The Juniper Session Smart narration is confirmed as stated: JSA112183 is still a client-rendered shell no transport reads, and Singapore's CSA AL-2026-174 (2026-12-04) relays the same ranges and CVSS. The Drupal 2026-11-18 and SEPPmail 2026-11-26 records are append-only; the next record on each entry declares the change.
- **Cleanup wave 05 claim** (closed as a watch item): the operator decided on 2026-12-04 not to start waves 05 to 10.
- **N-able `actions[0]`** (new, carry-forward): the closing loop's first pass flagged (pre-existing) that the action restates the hunt the Detection line gives. Text this fire did not change; the next truth pass decides it.
- **Version effect** (new): no fire has run on v4.68 to v4.81. Resolution: the next audit measures them.
