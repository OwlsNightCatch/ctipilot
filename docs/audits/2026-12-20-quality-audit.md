# Quality audit — 2026-12-20

**Run record:** [runs/2026-12-20/2026-12-20T1406Z-audit.md](../../runs/2026-12-20/2026-12-20T1406Z-audit.md) · **Prompt:** v4.147 executed, v4.148 shipped · **Window:** 2026-12-13T14:06Z → 2026-12-20T14:06Z (the trailing week since the 2026-12-13 audit, 168 h gap)

- Facts (generated): 2 new entries (incident/notable, vulnerability/high) · 48 changelog records on 48 existing entries (correction 27, improvement 7, update 14; 8 internal) · 19 registry keys added · cves_seen +8 new, 0 bumped · KEV window 37 addition(s), 14 not covered at the fire's start (13 unmentioned, 1 mention-only), 0 left open, window ending 2026-12-20T14:06Z · 0 open backlog rows · probe of 345 sources: failed 4, new 70 (66 items), partial 3, quiet 266 (254 left out of the slices), stale-feed 2 · re-sweep items G1 5 (3 borderline), G2 16 (12 borderline), G3 8 (5 borderline) · truth passes 89 entries (clean 40, factual-error 9, imprecision 40) · fixes after a last verifier pass 5 (held 5).

## 1. Method

Scheduled weekly audit, claimed on `main` before the first spawn (`work/2026-12-20T1406Z-audit/audit.claim`, base `ccc202ad`). The older claim on `main` (`work/2026-10-21T1147Z-audit/audit.claim`, a partial cleanup wave) was ignored, as last week: the operator closed cleanup waves 05 to 10 on 2026-12-04.

- **Fires in the window:** seven daily intel fires, 2026-12-14T0355Z to 2026-12-20T0355Z (`sweep-gaps.txt`). The only unswept stretch is the tail after the last fire, 2026-12-20T03:55Z to 14:06Z (10.2 h), which the next fire's window covers.
- **Truth passes:** TA to TF (`cti-research`), 89 entries read whole, 3,636 claim rows, every claim answered (`claim_ledger.py --truth-coverage`, `work/2026-12-20T1406Z-audit/truth-T{A..F}.yaml`). Each pass also re-read the fixes made after its fires' last verifier pass: 5 leads, all 5 held.
- **Cited-page pre-pass:** `page-checks.txt` raised 8 WARNs at Phase 0: two evidence quotes on Publica (BPK's notices moved to a subpage), the Unit 42 quote on NemesIIS, the DrayTek repository quote and two DrayTek version bounds no cited page carries (the repository is gone), and two Broadcom release-note dates on VMSA-2026-0011. All eight are fixed inside this fire's records on those entries, the Unit 42 quote last: a re-run over the window after the other fixes (`--page-checks-since 2026-12-13`) still raised it, because Unit 42 reworded its 12 December update (the page's modified date is 2026-12-17). The quote now carries the current wording, and the final re-run reads 0 warn.
- **Coverage re-sweeps:** G1 (vulnerabilities), G2 (incidents, home region and policy) and G3 (research blogs), one spawn each, 29 items returned.
- **KEV window:** 37 additions. The 14 not covered at the fire's start are all the 2026-12-16 batch of older flaws (2022 to 2025 CVEs); one of them, Next.js CVE-2025-29927, is MENTION-ONLY. They stay a borderline drop (section 4). The store-wide check (`--store-untagged`) found no entry that says exploited without `cisa-kev`.
- **Page reads:** before the closing loop the run's shared cache held 1,818 page bodies of 1,167 distinct URLs (`fetch_source.py manifest`) from the truth passes, the re-sweeps and the main agent's confirm-before-reverse reads.
- **Budget:** 9 of the 10 research spawns (6 truth passes, 3 re-sweeps), 1,821,533 sub-agent tokens; the closing loop's 24 verifier shards read 1,392 claims against the 1,200-claim budget for 5,999,388 tokens; 7,820,921 sub-agent tokens in all (`budget.tsv`).
- **Closing verifier loop:** three passes of eight shards, every claim answered: `first` over 448 claims (truth 40, editorial 19), `post-fix` over 475 (truth 13, editorial 16) and `post-fix` over 469 (truth 10, editorial 4: 33 of its 44 findings applied, 11 declined). The budget was spent after the third pass, and the fix-check over its fixes would have read 70 claims (42 changed), over the 40-claim allowance, so the ledger refused it. The loop ended on the budget cut (`verification.budget_cut`) with residual 14. No verifier read the third pass's 33 fixes; the main agent swept them for the classes the pass named and the gate passed them. They are listed in the watch items (section 10) for the next audit.

## 2. Verdict

**40 of 89 entries clean, 40 with imprecisions only, 9 with factual errors.** The 89 include 17 entries of July to September that the 2026-12-13 audit's records brought back into the window. No fabricated quote was found. Two older entries still carried attacker-chosen names (CitrixBleed 2: file names and a file-sharing host; Gunra: an account name and two file extensions); all are removed.

- **Publisher revisions after the entry's last record** remain the largest class: 18 of the 49 non-clean entries. The revision watch had listed seven of the revised pages behind this week's findings to the fires, and no fire recorded them (section 5, item 1). v4.148 makes an upgrade instruction a signal line and asks a reason of its own for every dropped page that names a fixed build.
- **The 17 older entries read whole for the first time since the 2026-12-13 audit tagged them:** 16 were non-clean in the truth passes (Rejetto was clean), two of those findings were later declined (Gambit, Zimbra), and they carry 5 of the 9 factual errors (CitrixBleed 2, Lazarus, Adobe Commerce, JFrog, the third N-able chain). The defects sat in text the 12-13 records did not change, which that audit's closing loop therefore never read: unsourced attribution or detail, vendor modality stated flat, and statuses that later reporting superseded. Recommendation 2 asks the operator for a re-verification queue for the July to September store.
- **The nine factual errors:** BTEE (the FMEP had confirmed the attack itself), Lazarus (a detection clause no source supports), CitrixBleed 2 (five sectors no source names), Cisco FMC ("shipped with no fix"), JFrog ("no configuration workaround"), the third N-able chain (Storm-1175 named on no cited page), Adobe Commerce (exploitation framed as unresolved after the KEV listing), N-able's 33 flaws (fix target superseded by 2026.4.2) and nginx2root (Synology's fixed builds called pending). All corrected or updated (section 3).
- **Two late-coverage items recovered:** ServiceNow AI Platform CVE-2026-138442 (vendor-detected limited exploitation; the 12-18 and 12-19 fires dropped it as patched on hosted instances, but self-hosted instances stay exposed) and the Abacus Research AG incident (its notice of 2026-12-14 says a ransomware attack it stopped before encryption accompanied the intrusion at the ERP supplier of Swiss municipalities; last week's watch item), both new entries. Trellix's own advisory and two research items on ARTEX reached their entries as update records (section 4).

## 3. Findings — false or erroneous published intelligence

### In-scope entries (truth passes)

Record times are 2026-12-20, UTC. Every row's record is listed under the entry's `updates[]`.

| Entry | Verdict | Defect | Ground truth | Fix (record) |
|---|---|---|---|---|
| 2026-05-17 F5 iControl REST | imprecision | log review anchored on ENISA's 2026-11-23 exploitation date | the EUVD record now dates exploitation from 2026-12-16 | `correction` 15:31:00Z |
| 2026-07-09 Balbooa Forms | imprecision | "fixed the same day"; uncited municipal-estate claim | mySites.guru: 2.4.1 released the next day | `correction` 15:36:31Z |
| 2026-07-09 MassTraction | imprecision | "Chinese-language build artifacts"; uncited Roundcube prevalence clause | Proofpoint: Chinese-language artifacts in the phishing email, cluster suspected China-aligned | `correction` 15:17:46Z |
| 2026-07-10 CitrixBleed 2 | factual-error | five sectors no source names; token survival stated as certain; attacker-chosen file names and a file-sharing host | Huntress names no sectors; Citrix CTX693420 fixed builds and CVSS 4.0 score | `correction` 15:25:21Z |
| 2026-07-26 Rapid7 WebDAV | imprecision | 2,384 "launches"; title states the tooling as LLM-written; credibility 1 and multi-source | Rapid7: 2,384 recorded interactions with the campaign folder, LLM origin hedged, Rapid7 the only analyst | `correction` 15:17:46Z (B2) |
| 2026-08-04 Cisco Secure FMC | factual-error | advisory "shipped with no fix", "unpatched for five months" | Cisco's revision table; VulnCheck patch-diffed a fixed build in March | `correction` 15:30:04Z |
| 2026-08-08 macOS Screen Sharing | imprecision | Apple's "may be able to authenticate" stated flat; exposed-population descriptor | Apple's advisory; Calif | `correction` 15:31:00Z |
| 2026-08-11 Gunra | imprecision | affected and fixed versions called unstated; attacker-chosen account name and file extensions | Fortinet FG-IR-24-535 | `correction` 15:25:21Z |
| 2026-08-12 Lazarus Dream Job | factual-error | uncited static-asset-path detection clause; unhedged Enveil and Roundcube statements | Check Point names no static-asset path; its hedges on Enveil and Roundcube | `correction` 15:17:46Z |
| 2026-08-15 DGFiP | imprecision | Zéro Logement Vacant named on no cited page; three clauses say more than their page | ZATAZ; The Hacker News | `correction` 15:15:13Z |
| 2026-08-16 Adobe Commerce | factual-error | exploitation framed as unresolved; a session switch mapped as cookie theft | CISA KEV listing of 2026-09-24 | `correction` 15:34:08Z |
| 2026-08-31 LiteLLM, RAGFlow, Kestra | imprecision | Microsoft's hedged initial access stated as fact; Starlette advisory date | Microsoft's "likely"; the GitHub advisory of 2026-05-21 | `correction` 15:17:46Z |
| 2026-09-01 JFrog Artifactory | factual-error | "no configuration workaround published"; "may allow" stated flat | JFrog's advisory publishes a workaround (an additional join key) | `correction` 15:32:55Z |
| 2026-09-07 N-able third chain | factual-error | Storm-1175 and StormEncryptor "confirmed" for the August chain, cited to Huntress; re-compromise stated flat | Huntress names neither and hedges which exploit was used | `correction` 15:34:08Z |
| 2026-09-08 StyleSmuggler | imprecision | Magento Open Source scope 2.4.4 to 2.4.9 | Adobe's bulletin: 2.4.6 to 2.4.9; Sansec's revised page adds log-poisoning variants and a later chain | `correction` 15:35:30Z |
| 2026-09-24 WordPress page template | imprecision | three clauses cited to a page that lacks them; NVD figures on no cited page | the cited blog page; Wordfence's rating | `correction` 15:36:31Z |
| 2026-10-09 Publica | imprecision | BPK citations point at a hub page | BPK's PK Softech subpage | internal `correction` 15:15:13Z |
| 2026-10-13 Danfoss | imprecision | fix status not updated | Danfoss's software page lists AK-SM 800A 5.5.2; the advisory still names an upcoming 5.5.x | `update` 15:28:34Z |
| 2026-11-07 Brotli | imprecision | Secure Workload fix 22.14.0 | Cisco's advisory v1.17: 4.1.x | `improvement` 15:44:06Z |
| 2026-11-10 N-able 33 flaws | factual-error | fix target Hotfix 5 and Hotfix 4 | N-central 2026.4.2 of 2026-12-14 completes the remediation | `update` 15:39:57Z |
| 2026-11-11 Vates Xen Orchestra | imprecision | possible impact stated flat; affected range | Vates's modality; the CVE record lists only 5.213.0 on the latest channel; priority raised to high (exploited, pre-authentication, on CISA's KEV list, management plane) | `correction` 15:36:31Z |
| 2026-11-18 Java4Shell | imprecision | Cisco advisory at 1.6; Splunk UBA in progress; Siemens list | Cisco 1.7; Splunk UBA unaffected; Siemens adds the Sinteso FS20 EN tools | `update` 15:44:06Z |
| 2026-11-19 nginx2root | factual-error | Synology's DSM Enterprise 1.0 fix "still ongoing"; HTTP/2-off advice | SA-26:20 revision of 2026-12-11 lists fixed builds | `correction` 15:44:06Z |
| 2026-11-22 MONAI Label | imprecision | upgrade target 0.8.6 | 0.8.7 to 0.8.9 fix further critical flaws; the project asks operators to run 0.8.10 | `update` 15:44:06Z |
| 2026-11-25 BACS AI-agent attacks | imprecision | headline count stale (twelve reports of 2026-12-06) | Keystone-SDA of 2026-12-16: 29 confirmed attacks | `update` 15:15:13Z |
| 2026-11-25 GreyNoise GT13 | imprecision | access stated as held now; "seven sectors" as a count | GreyNoise: visibility to 2026-11-02, an open sector list | `correction` 15:36:31Z |
| 2026-11-25 VMSA-2026-0011 | imprecision | CVSS 8.5 for CVE-2026-123912; VMSA-2026-0012 not reflected | Broadcom's README: 8.4; VMSA-2026-0012 of 2026-12-17 | `update` 15:44:06Z |
| 2026-11-26 1Password | imprecision | `event_date` was the disclosure date | root-cause report: malicious code in production and data downloaded on 2026-11-19 | internal `correction` 15:17:46Z |
| 2026-12-01 CODESYS | imprecision | device-maker coverage stopped at Schneider's first list | Schneider v4.0.0 of 2026-12-18; Lenze's pre-notification | `update` 15:28:34Z |
| 2026-12-04 Acronis | imprecision | build worded "as read on 2026-12-19" | the notice's own revision date, 2026-12-17 | internal `improvement` 15:44:06Z |
| 2026-12-10 NemesIIS | imprecision | Trend Micro, Huntress and Etherscan revisions not carried | Trend Micro of 2026-12-17; Huntress update #9; Etherscan | `update` 15:28:34Z (with G3#3) |
| 2026-12-10 F5 BIG-IP APM | imprecision (low) | EUVD "updated on 2026-12-10" | the record is now stamped 2026-12-16, same exploitation date | internal `improvement` 15:25:21Z |
| 2026-12-10 Linux BPF | imprecision (low) | EUVD "updated 2026-12-09" | the record's own revision stamp | internal `improvement` 15:25:21Z |
| 2026-12-12 NetScaler | imprecision | CVE-2026-141123 "lets" | the bulletin's "could allow" | internal `correction` 15:50:14Z |
| 2026-12-15 Operation Dystopia | imprecision | "12 countries" unattributed | Eurojust counts 12, Europol's release lists 13 | `improvement` 15:15:13Z |
| 2026-12-16 BTEE | factual-error | "no public confirmation by the FMEP" | the FMEP's notice of 2026-12-16 | `correction` 15:15:13Z (with G2#2) |
| 2026-12-16 DrayTek | imprecision | primary repository gone; lower version bounds were its alone | NCSC Ireland and VulDB's CVE record: up to 4.4.6.3, CVSS 4.0 10.0 | `correction` 15:50:14Z |
| 2026-12-16 TYPO3 | imprecision | SA-035's file deletion tied to SA-036 | SA-035 needs an upload field in the form | `correction` 15:50:14Z |
| 2026-12-17 Axpo | imprecision | "own release not found" | Axpo's media release of 2026-12-16 | internal `improvement` 15:25:21Z |
| 2026-12-17 Lausanne tl | imprecision | theme tag `ot-ics` | customer-data theft, no OT impact stated | internal `correction` 15:15:13Z |
| 2026-12-17 Cisco ASA and FTD | imprecision | Exposure line omits DefaultRAGroup and SAML | advisory v1.1 | `update` 15:50:14Z |
| 2026-12-17 Barracuda ESG | imprecision | automatic-patching qualifier and advice superseded | Barracuda's revision of 2026-12-18 | `update` 15:50:14Z |
| 2026-12-17 Dirty Wrap | imprecision | Debian packages "still vulnerable" | Debian's fixed kernels 6.1.195-1 and 6.12.122-1 | `update` 15:25:21Z |
| 2026-12-18 Claris FileMaker | imprecision | exploitation dated from 2026-11-23 | the EUVD record now dates it from 2026-12-16 | `update` 15:50:14Z |
| 2026-12-19 Keycloak | imprecision | `auth: post-auth` on no cited page; priority `notable` against a vendor-assessed Critical | Red Hat's CVE page: CVSS 3.1 8.1, low privileges; its statement assesses the flaw as Critical, a 0-click account takeover (priority now `high`); it puts CVE-2026-114461 in the WebAuthn passwordless authenticator and lists the fixed Red Hat builds | `improvement` 15:50:14Z |

Three further records did not come from a truth-pass verdict: the PHP 8.5.13 entry's watchTowr FAQ no longer resolves, so its October background now rests on The Register and watchTowr's no-exploitation statement is gone (`correction` 16:02:22Z); Trellix's own advisory reached the Trellix entry (G1#2, `update` 15:50:42Z); and the ARTEX entry took Atos's web-shell analysis and Okta's Auth0 tenant compromise (G3#1, G3#2, `update` 16:00:56Z).

Several corrections on the older entries also cut background sentences to bring the main analysis within its bound: macOS 542/550, Gunra 1,100/1,100, Lazarus 1,098/1,100, LiteLLM 1,092/1,100 and StyleSmuggler 1,068/1,100 (the facts command's `#` lines).

### Declined and resolved false alarms

- **Gambit "three of the four Hermes intrusions"** (TB, low confidence): the sentence cites Unit 42 and Tenable, which carry two cases; the third is Gambit's own case (a skill to remove Hermes's content filters, used after newer models refused), on the Gambit report the same paragraph cites. Declined.
- **Xerox "newly listed"** (TD, low confidence): the 2026-11-08 audit compared bulletin v6 with the earlier version it had read; Xerox no longer publishes that version, so the comparison cannot be re-read, which does not make it wrong. Declined.
- **Wastewater `public-sector`** (TA, advisory): dropping the tag would take the entry out of the constituency exception that keeps a technique-less routine incident (v4.79), and its source ties the plant to the communes. Declined.
- **GreyNoise sk185169 label** (TD, low confidence): the clause rests on the 2026-09-24 revision the label names. Declined.
- **Lazarus "FudModule v3.1"** (TB): Check Point's own heading reads "FudModule v3.1", so the label stays; the closing loop restored it after the correction had removed it.
- **Zimbra "lists no CVE"** (TD): Zimbra's table assigns CVE-2026-137847 to the 10.1.21 password-recovery fix, but the CVE was published on 2026-12-03, so the 2026-10-02 section was true when written, and the id belongs to a different flaw from the entry's. The closing loop reverted the correction; the entry has no record from this audit.
- **LiteLLM and Starlette scores** (TA): the correction removed CVSS 8.7 and 6.5 as printed on no cited page, but both GitHub advisories print them as the CVSS overall score (the cached extract had dropped the line). The closing loop restored them.
- **Trellix `critical`** (TF, low confidence): kept `high`. Trellix deployed hotfixes automatically from 2026-12-12 and states exploitation against a small number of internet-facing appliances; the update record says so.

### Root causes

- **Publisher revisions after the last record** (18 of 49): F5 iControl, Publica, Danfoss, Brotli, N-able, Java4Shell, nginx2root, MONAI, VMSA-2026-0011, CODESYS, NemesIIS, F5 APM, Linux BPF, DrayTek, Cisco ASA, Barracuda, Dirty Wrap and Claris. Section 5 item 1.
- **Older entries read whole** (16 of 49): the July to September entries the 2026-12-13 audit tagged. Recommendation 2.
- **Vendor modality stated flat** (macOS, JFrog, Vates, NetScaler, GreyNoise, LiteLLM): the class v4.121's sweep targets, here in text written before it.
- **ENISA re-dating exploitation:** the EUVD records behind F5 iControl and Claris moved their exploitation start from 2026-11-23 to 2026-12-16. Both log-review windows now say so.

### Minor imprecisions without a record

- The 2026-11-26 record summary on Java4Shell names a ClearPass fix date its section no longer repeats; record summaries are append-only, so it stays (section 8).

## 4. Findings — missing or incomplete coverage

### Recovered

- **New entry: ServiceNow AI Platform CVE-2026-138442** (G1#1), `high`, Admiralty A/2. ServiceNow says it detected limited exploitation of the unauthenticated script-sandbox escape before remediation. Late coverage: the 12-18 and 12-19 fires dropped it as patched on hosted instances without a KEV listing. Self-hosted and partner-managed instances stay exposed until they reach the builds of advisory KB3241765, which leaves a defender action, and the vendor's own exploitation statement clears the bar.
- **New entry: Abacus Research AG** (G2#1), `notable`, Admiralty B/2, new registry key `incident:abacus-research-cyberattack-2026-12`. Abacus's notice of 2026-12-14 says a ransomware attack it stopped before encryption accompanied the intrusion it reported on 2026-12-09, it paid no ransom, and contact data of staff and sales partners was taken from its mail server. Customer ERP systems are not affected. Abacus counted about 570 Swiss municipalities and cities and six cantonal administrations among its customers in its figures for 2021. A miss: no fire recorded the notice, and last week's report carried Abacus as a watch item.
- **Update records:** Trellix's own advisory on the Trellix entry (G1#2); Atos's web-shell analysis and Okta's Auth0 tenant compromise on ARTEX (G3#1, G3#2; Okta's advisory of 2026-12-15 is a rotation miss, section 5 item 3); AhnLab ASEC's root cause on NemesIIS (G3#3, inside the record that also carries the truth pass's revisions); the FMEP's own notice on BTEE (G2#2, inside its correction).

### Correctly droppable

- **G1#3 NemesIIS at the US Justice Department:** the department confirms the incident, but data theft rests on Gambit through Forbes and SecurityWeek, and the earlier fires' reopen condition (department-confirmed data theft or a European public body) is not met.
- **G1#4 Apple 27.3 round:** a single journalistic source on public exploits, with no vendor or CISA exploitation statement; the 12-15 and 12-19 fires dropped it for the same gap.
- **G1#5 KEV batch of 2026-12-16** (14 older flaws, the 14 open KEV rows): catalogue additions of old, patched flaws with no named actor; the one new exploitation context (ACN on Tomcat) is a news relay of an unread primary. The 12-17 fire's run record holds the same drop.
- **G2#3 Czech Interior Ministry:** ministerial and prime-ministerial statements in a political dispute and NÚKIB's monthly statistics; the October 2023 entry and the union-application route are already in the entry, so there is no technical delta.
- **G2#4 ILS Erding:** one press report of a precautionary shutdown after a state-office warning about an unnamed Microsoft flaw; no product, CVE or compromise named. Reopen when the Landratsamt or the LSI names the flaw.
- **G2#5 to G2#16:** Neuchâtel's third precautionary shutdown (no product or compromise named), Planet IC (no in-window primary), Orlen (political attribution hint), Belgium's SPF Finances and ISSeP, Digitec Galaxus (private retailer, partner unnamed), the Schaffhausen telephony outage (technical cause), GESBAC (unnamed Microsoft flaw, no Swiss customer), UKAEA (last week's reason holds), Alberta, the Federal Council's answer to Ip. 26.4364 (dated 2026-11-18, before the window) and Ip. 26.4794 (questions only). Each returned with its reopen condition in `findings.G2.yaml`.
- **G3#4 Thinkst Artex-Killa:** one vendor's deception script tested on its own runs. **G3#5 FBI PSA of 2026-12-05:** dated before the window, and the entry carries the FBI's earlier product. **G3#7 US State Department:** a relayed memo with no vector. **G3#8 Citizen Lab BADFRIEND:** fixed since October, test infrastructure, no European government victim.

### Unswept

Items dated in the unswept stretch (2026-12-20T03:55Z to 14:06Z) are left to the next intel fire:

- RTS and Le Temps of 2026-12-20: the commune of Liddes and the Grand-Saint-Bernard tunnel confirm data taken at the BTEE provider (G2#2's second half).
- G2#8 Australia's Department of Home Affairs (2026-12-20), and G3#6 ENISA's draft technical advisory on AI-powered threats (relayed on 2026-12-20).
- G1's gap list: Apache Traffic Server 9.2.17 and 10.2.2, sigplus for Joomla 1.5.0.310, Debian DSA-6723-1 for Chromium, and Symetrix Edge CVE-2026-156190 to CVE-2026-156192.

### Not attempted

G2 did not read `ag-ch-medienmitteilungen` (HTTP 473 on every transport, a holiday outage; re-probe from 2027-01-05), `prodaft` (no dated listing on any transport) or `ico-uk` (HTTP 403, demoted this fire). G1 and G3 attempted every source in their ledgers.

## 5. Findings — systemic / operational

1. **Revision watch (fix-effectiveness of the 2026-12-13 pattern extension).** The truth passes still found 18 entries behind a publisher revision (section 3). This week the watch was not the gap: it listed seven of the revised pages behind this week's findings to the fires' S1 slices (Cisco ASA v1.1, Siemens SSA-810379 V1.2, Synology SA-26:20's fixed-build rows, Cisco's Java advisory, Barracuda, TYPO3 SA-035 and Keycloak), and no fire recorded them. The 2026-12-18 and 12-19 fires dropped three in a lumped list, and Synology's "Upgrade to … or above" rows were tagged as having no signal words. v4.148 adds upgrade instructions to the watch's signal lines and asks the slice for a reason of its own for every dropped page that names a product, a fixed build or an upgrade target (section 7). The EPSS placeholder of `norm` 5 worked, but half of the window's EUVD leads were ENISA's "updated" stamp alone; `norm` 6 compares that stamp as a placeholder too, so a changed exploitation date still shows (F5 iControl and Claris moved from 2026-11-23 to 2026-12-16 this week). The Danfoss watch miss now has a measured cause: its pages were reported re-rendered on every fire from 12-14 to 12-17 and so never compared. The watchTowr FAQ behind the PHP entry was reported gone from 12-14 and repointed by this audit.
2. **Verifier loops (fix-effectiveness of v4.121's class sweep).** 8 loops in the window, 0 ended on a confirmed CLEAN, 6 on an early exit with a CLEAN fix-check, 2 on NEEDS_FIXES (the 2026-12-13 audit's budget cut and the 12-17 fire's early exit on the fix-check's own findings); 4.9 iterations per fire against 6.0 the week before. All 5 fixes made after a last verifier pass held under the truth passes.
3. **Rotational lookback.** One rotation miss: Okta's Auth0 post of 2026-12-15 (G3#2). Okta's feed carries only its newest posts and never listed it, so the 12-15 to 12-17 probes read the source as quiet (newest item 2026-12-08). The note on `okta-threat-intelligence` now says so (watch item). No sweep defect: the other recovered items were judgment drops (ServiceNow by the 12-18 and 12-19 fires) or misses without a source gap (Abacus).
4. **Length bound.** Five of the eight entries last week's report carried over their bound are now within it through this fire's corrections (section 3). Zammad, eMudhra and AhsayCBS took no record this week and remain over. No window-active entry is over its bound (`window_review.py`); store-wide, outside the legacy entries, 209 are.
5. **Window composition** (`window_review.py`, to 2026-12-20T16:04Z, this fire's two entries included). 32 entries filed: critical 3, high 9, notable 14, routine 6. The high share is 28%, above a quarter; the ninth high entry is Keycloak CVE-2026-127227, which this fire's improvement re-graded to high, and a re-grade of all nine (Ivanti ITSM, Popup Maker, Oracle's Critical Security Patch Update, Trellix, Drupal, SonicWall SMA, Samba, ServiceNow, Keycloak) found each holds the bar. `actions[]` empty on 44%, none with three or more. Ratings A2 15, B2 12, B3 3, A3 1, C3 1. 2.2 techniques per entry; the five with none are routine constituency incidents (v4.79). No CVE-sharing pair without a link, no unkeyed actor designation (`coverage_lookup.py unkeyed`: 0), no expired backlog hold. NemesIIS took eight update records in the window, each with a new fact.
6. **Mechanical checks.** `kev_window_diff.py --store-untagged`: 0 entries. Exploitation-consistency and entry-shape checks over the 92 window-active entries: 0 fail, 0 warn. The KEV-feed citation `kev-tag` writes since last week appears on 4 window entries.
7. **Sources.** `us-treasury-ofac` read only a client-rendered shell; it now probes OFAC's JSON listing index, which `sitemap` reads as a dated listing (3,195 actions, newest 2026-12-18). `ico-uk` answers HTTP 403 to every reader, WebFetch included, and is demoted. `ag-ch-medienmitteilungen` answers HTTP 473 on every transport, a holiday outage; its note says to re-probe from 2027-01-05. `ransomware-live` failed once and read relevant on the re-probe. `cert-pl` and `watchtowr` are current (newest 2026-12-18) with nothing relevant, and `horizon3-ai` reads through WebFetch with every CVE covered; notes added on each. `fortinet-psirt` and `redhat-product-security-cve` (last week's fixes) read relevant. The jina reader pool is exhausted, a normal state the ladder works through.
8. **Gate and tools.** `check_run.py`'s date test did not accept NCSC-NL's day-first hyphenated dates (`12-08-2026`) or the Japanese form of Trend Micro's revision table (`2026年12月17日`, found by the closing loop's gate); `parlament` dated a parliamentary affair by its last record change, so the planner put a Federal Council answer of 2026-11-18 on 2026-12-18 (G2#15). Both fixed with tests (section 7).
9. **Telemetry.** Measured cost per intel fire: $11.79 (12-14), $40.46 (12-15), $74.41 (12-16), $77.73 (12-17), $54.47 (12-18), $39.78 (12-19), $27.81 (12-20). The 12-16 and 12-17 fires carry most of it: 6 and 7 verifier iterations after first passes of 34 and 28 truth findings.
10. **Session discipline.** Six of this audit's truth passes kept helper scripts and row files in the harness scratchpad under shared names (`addrows.py`, `claims.tmp`), which every sub-agent of a fire is handed; TF's verdict rows landed in TB's and TE's claim files and were moved back (`truth-TB.misdirected-TF-rows.yaml`, `truth-TE.misdirected-TF-rows.yaml`), and every pass's coverage was re-counted afterwards (section 1). v4.148 confines sub-agent scratch files to `work/<run-id>/` under the agent's own name. ATT&CK pin up to date: local v20.1 == upstream latest v20.1.
11. **Warning sweep.** Phase 0 `check_run.py --all`: 36 pass · 0 warn · 0 fail · 30 acknowledged. No acknowledgment added or removed.

## 6. Priority calibration

Not due: the December calibration is in the 2026-12-06 report.

## 7. Fixes shipped in this commit

- **Prompt v4.148** (banners of `prompts/cti-run.md` and `prompts/quality-audit.md`, `prompts/CHANGELOG.md`): the release that carries the tool and agent changes below.
- **`.claude/agents/cti-research.md` and `cti-verification.md`:** scratch files go only under `work/<run-id>/` with the agent's own name or tag, never into the harness scratchpad (section 5, item 10).
- **`tools/revision_watch.py`:** `NORM` 6 compares EUVD's "updated <date>" stamp as a placeholder; `SIGNAL` matches upgrade instructions ("upgrade", "update to", "or above", "or later", "or higher"); the slice header asks for a reason of its own for every dropped page whose added lines name a product, a fixed build or an upgrade target. Tests 30 of 30 (`test_a_fixed_build_row_worded_as_an_upgrade_is_a_signal_line`).
- **`tools/fetch_source.py`:** `parlament` dates an affair by its latest event, the record change only where none parses; `sitemap` reads a JSON listing index (an array of objects with a title, a URL and a date) as a dated listing. Tests 69 of 69 (`test_a_json_listing_index_reads_as_a_dated_sitemap`).
- **`tools/check_run.py`:** the date test accepts the day-first hyphenated form (`12-08-2026`) and the CJK forms (`2026年12月17日`, `12月17日`, Korean `2026년 12월 17일`). Tests 53 of 53.
- **`sources/sources.json`:** `us-treasury-ofac` probes `/recent-actions/index.json`; `ico-uk` demoted; `trellix-trust` (Trellix's security advisories, reliability A) added as a candidate; notes on `horizon3-ai`, `watchtowr`, `cert-pl`, `ico-uk`, `us-treasury-ofac` and `okta-threat-intelligence`. `state/source_health.json` carries the re-probes.
- **`entities/registry.yaml`:** 19 keys: 18 products the records name (Lenze's PLC Designer and controllers and Schneider Electric's devices on CODESYS; Siemens's Sinteso, Cerberus and SWING tools on Java4Shell, SiPass and Siveillance Video on NemesIIS) and `incident:abacus-research-cyberattack-2026-12`.
- **`retros/dispositions/2026-12-20T1406Z-audit.yaml`:** 12-16#R6 decided (section 8).
- **Entries:** two new entries and 48 records (sections 3 and 4 and the facts line).
- **Warning ledger:** unchanged.

## 8. Run retrospectives

The seven fires' retros (12-14 to 12-20) made 41 suggestions, all decided before this audit by the per-fire platform reviews (`retros/dispositions/platform-review-k7x2.yaml`): adopted 24, rejected 13, deferred 4. `retro.py digest` lists none open. One deferred suggestion named this audit as its condition and is decided here; the other three (12-14#R1, 12-18#R6, 12-20#R1) keep their reopen conditions.

| Decision | Suggestion | Evidence and reason |
|---|---|---|
| adopted | 12-16#R6 | TD re-judged the Cisco FMC source-label date: the advisory is now labelled by its printed First Published date (2026-03-04) inside the entry's correction. The Java4Shell record summary of 2026-11-26 stays as written, because record summaries are append-only (`retros/dispositions/2026-12-20T1406Z-audit.yaml`) |

What the fires' "unsure" items turned out to be:

| Fire | Item | Outcome |
|---|---|---|
| 12-14 | Use-After-Rebirth dropped under the regular-cycle rule; Ven0m held on leak-site claims | Use-After-Rebirth not re-judged, since no truth pass or re-sweep raised it; the Ven0m claims now have victim statements, carried on the BTEE entry (G2#2, section 4) |
| 12-15 | PAN-OS `mitigation-only` dropped; Czech T1190 on one flaw claim | both entries clean: Palo Alto's advisory lists fixed builds on every supported branch (TF), and the Czech body hedges the unconfirmed flaw claim (TA, low-confidence note) |
| 12-16 | Trellix kept `high` | kept: Trellix's own advisory (G1#2) states exploitation against a small number of internet-facing appliances and automatic hotfixes from 2026-12-12 |
| 12-16 | wastewater entry keeps `public-sector` | kept (section 3, declined) |
| 12-17 | SAP, Drupal and Oracle priorities | all three entries clean: SAP `high` holds against the critical bar (TE), Oracle's counts recounted from the risk matrices (TF); the re-grade keeps Drupal and Oracle `high` |
| 12-18 | PingAM `critical`; Ti&m and SIG `routine`; Joomla and FileMaker `notable` | PingAM clean, `critical` holds (KEV-listed, unauthenticated, identity infrastructure, no default mitigation; TF); Ti&m and SIG clean (TA); Joomla clean, `notable` holds; FileMaker took the EUVD re-dating update and stays `notable` |
| 12-19 | 1Password `event_date` | moved to 2026-11-19, the day the root-cause report puts malicious code in production and data downloaded (internal correction) |
| 12-19 | Keycloak CVE-2026-114461 `auth` | Red Hat's CVE page (low privileges required) now cited for it |
| 12-19 | Acronis build 1.9.3.1036 | the 2026-12-19 section now names the notice's own revision date (internal improvement); the earlier section's build stays Help Net Security's reading |
| 12-20 | Samba `high` without stated exploitation | entry clean, `high` holds (TF): default-configuration anonymous credential theft and a pre-authentication LDAP overflow with no workaround |

## 9. Recommendations (operator decisions, not shipped)

1. **Non-adversarial items** (carried from 2026-10-11, recommendation 2 of 2026-12-13): carried, no new evidence this week.
2. **Re-verify the July to September store** (new). Sixteen of the 17 entries of July to September that the 2026-12-13 audit's records brought back into the window were non-clean when read whole, with 5 of this week's 9 factual errors. The legacy queue (`legacy_review.py`: 306 pending) holds only the v2-migrated entries, and a trailing-window audit reaches these entries only when a record touches them. Options: a partial-audit queue for the 2026-07 to 2026-09 entries, oldest first, worked like the legacy review, or a standing quota of older entries in each weekly audit's truth passes.

## 10. Watch items

- **Publisher revisions** (carried): 18 of 49 non-clean entries this week; seven of the revised pages reached the fires through the watch and were not recorded. Resolution: a week in which the truth passes find no revision the watch listed and the fires left unrecorded, measured on v4.148.
- **Danfoss watch miss** (carried, cause measured): the pages were reported re-rendered on every fire from 12-14 to 12-17 and so never compared. Resolution: the watch compares a page that re-renders on consecutive fires, or two weeks without a repeat.
- **Verifier loops** (carried): 6 of 8 loops ended on a CLEAN fix-check, the first week of the two the resolution needs. Resolution unchanged: two weeks with most loops ending on a confirmed CLEAN or a CLEAN fix-check.
- **Over-length entries** (carried): Zammad 1,021/550, eMudhra 878/550 and AhsayCBS 599/550 as last measured; the other five are within bound. Resolution: each trimmed by a record.
- **`ico-uk`** (closed into a re-probe watch): demoted on HTTP 403 to every reader. Resolution: a reader that returns the listing, then re-promotion.
- **`ag-ch-medienmitteilungen`** (new): HTTP 473 on every transport, a holiday outage. Resolution: a relevant read on the re-probe from 2027-01-05, or a fix to its recipe.
- **Okta's feed gap** (new): the feed lists only its newest posts and missed the Auth0 post of 2026-12-15. Resolution: a recipe that reads the blog listing, or a month without another missed post.
- **Abacus Research AG** (closed): published as an entry (section 4).
- **Swiss wastewater plant** (closed): the backlog row was published as an entry on 2026-12-16 at `routine`.
- **UK Atomic Energy Authority** (closed): G2#13 found last week's drop reason still holds.
- **Unswept tail** (new): the Liddes and Grand-Saint-Bernard statements, Australia's Department of Home Affairs, ENISA's draft advisory and G1's gap list (section 4), left to the next intel fire.
- **Append-only record summaries** (settled): the Java4Shell record of 2026-11-26; no action.
- **Fixes no verifier read** (new): the closing loop's third-pass fixes on 22 entries (StyleSmuggler, N-able's 33 flaws, DGFiP, nginx2root, JFrog, macOS Screen Sharing, F5 iControl, LiteLLM/Kestra, Adobe CVE-2026-71362, Gunra, F5 APM, Cisco FMC, Trellix HX, MONAI Label, TYPO3, ARTEX, Masstraction, the third N-able chain, WordPress, NemesIIS, VMSA-2026-0011, FileMaker; `remediation.iter3.txt`). Resolution: the next audit's truth passes re-read them (`run_summary.py --unconfirmed-since 2026-12-20` lists them).
- **Closing-loop carry-forward** (new): the Lazarus headline's "confirmed compromises in France and Germany" against Check Point's "successful targeting observed"; "is covered separately" on the third N-able chain; Rapid7's T1036.002 and T1036.007, which the WebDAV entry's `techniques[]` omit; Dystopia's 12-versus-13 participant count as a reader-facing record. Resolution: each settled by the next truth pass that reads the entry.
- **Priority questions for the next calibration** (new): Trellix HX stays `high` because Hotfix 25 reaches online appliances automatically, but the internet-facing HX-DMZ appliances need the manual HX-DMZ Hotfix 1; Barracuda ESG stays `critical` although the patch now deploys automatically, because 9.1.x and earlier get none; Keycloak CVE-2026-127227 stays `high` on Red Hat's Critical rating and the public PoC, against a non-default brokering configuration. Resolution: the next monthly calibration decides each.
