# Lane K: the outside view

Verdict: **holds with changes.** The platform is good at one thing no comparator does: it keeps one current, sourced state of a finding, and it keeps what it decided to leave out. It is not first, not deepest, and not the richest machine feed. Build around the first and link out for the rest.

## 1. What was measured against

This lane compares with public products, not with a written standard. All pages were read on 2026-12-26.

**Events.** Chosen from the entries discovered since 2026-11-26 (list from the frontmatter).

| | Entry | Why this one |
|---|---|---|
| E1 | `2026-12-10/cve-2026-142748-nemesiis-...` (critical) | Exploited infrastructure flaw. Every comparator covered it. It is an outlier: 14 changelog records, 58 sources. Section 5 therefore checks speed over 18 more ordinary entries. |
| E2 | `2026-12-11/plume-castle-...` (high) | Actor report with one origin (Google). It tests what a retelling adds to a source. |
| E3 | `2026-12-22/ivanti-suspends-its-cloud-itsm-...` (high) | Supply-chain incident with no CVE. CVE platforms and most CERTs have nothing to hold it. |

**Comparators.**

| Comparator | Why | Page read |
|---|---|---|
| CERT-FR | Deep alerts, version history, JSON | https://www.cert.ssi.gouv.fr/alerte/CERTFR-2026-ALE-020/ |
| CISA | KEV, alert with revisions | https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-and-net-framework-require-immediate-patching |
| NCSC.ch (extra) | The home CERT of this constituency | Cyber Security Hub posts, read with `fetch_source.py ncsc-csh post 13320` |
| CCB Belgium (extra, E3) | The only national CERT found with an E3 advisory | https://ccb.belgium.be/advisories/warning-ivanti-itsm-cloud-security-incident-compromised-integration-credentials-used |
| Microsoft Threat Intelligence | First-hand telemetry on E1 and E3 | the two blog posts cited in the entries |
| Unit 42 (E1), Google GTIG (E2) | Own telemetry, and origin of E2 | https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/ and the GTIG post cited in the entry |
| OpenCVE | Named in the task | https://app.opencve.io/cve/CVE-2026-142748, https://docs.opencve.io/ |
| MISP | Named in the task | Public feeds of CIRCL and Botvrij, `misp-galaxy` |
| OpenCTI | Named in the task | https://docs.opencti.io/latest/usage/data-model/ |

**Not reachable.** `demo.opencti.io` gave no text, so OpenCTI is judged from its documentation. Cisco Talos refused its feed (403), so Unit 42 took its place. Times marked "day" have no clock time on the page.

**Times of this platform.** `discovered_at` is not the time a reader sees the entry. The live check came 0.7 to 2.4 hours later on these three. Median from fire start to live is 1.6 h over 37 fires, maximum 5.0 h (measured, `started` against `publish_checked_at`). The tables give both.

## 2. Event tables

### E1: CVE-2026-142748, .NET Framework on IIS

First signal: Microsoft's CVE record, 2026-12-08 17:59 UTC. This platform: discovered 12-10 04:42, live 12-10 06:25, so 36 h after the first signal. No fire ran on 12-08 or 12-09.

| Who | First published | Against `discovered_at` | Depth | What to do | Machine-readable | Updates |
|---|---|---|---|---|---|---|
| **This platform** | 12-10 04:42 | 0 | Cause, exploitation, detection by telemetry class. Fixed builds only for 4.8 and 4.8.1 ("for example") | Patch, restart, rotate keys and secrets, check Hyper-V hosts | JSON, STIX, MISP, CSV, RSS | 14 records to 12-24 |
| NCSC.ch 13320 | 12-08 23:17 | **29.4 h earlier** | Short: impact, prerequisites, exploitation status | Update, restart, WAF as a stopgap | Hub API (JSON) | 3 edits, last 12-09 14:36 |
| CERT-FR ALE-020 | 12-09 (day) | 5 to 29 h earlier | **Fixed build for every .NET branch and Windows version**, exploit constraints | Update, `web.config` stopgap, key rotation, **a log search pattern that it says gave no false positives so far** | JSON per alert, RSS | 4 dated revisions to 12-17 |
| CISA | KEV 12-09, alert 12-10 (day) | KEV earlier, alert same day | Affected versions, no exploitation detail | Patch, restart, verify, rotate keys, log review | KEV JSON | 2 dated revisions to 12-14 |
| Microsoft TI | 12-11 (day) | about 1 day later | Attack phases, worm, exploit mechanics, 16 technique ids | Four steps, **a key replacement script**, stopgaps | Hunting queries, indicators. MSRC also gives CSAF | Dated updates to 12-17 |
| Unit 42 | on or before 12-10 18:00 | unclear, page now says 12-11 | Clusters, ransomware, honeypot, three flaws together | Patch, rotate keys, product steps | Hunting queries, indicators | 9 dated notes to 12-17 |
| OpenCVE | CVE record 12-08, page history starts 12-17 | not comparable | CVSS, EPSS, KEV, CPE, history. "No solution or workaround provided in the CVE record" | None | REST API, webhook, mail | Every record change |
| MISP feeds (CIRCL, Botvrij) | none found | | | | | |
| OpenCTI | documentation only | | Would hold a Vulnerability, Reports, and relations with their own confidence | None by itself | STIX graph | Depends on the feeds connected |

### E2: PLUME CASTLE

First signal: Google, 2026-12-10 10:00 UTC (feed time). This platform: discovered 12-11 04:33, live 12-11 06:57.

| Who | First published | Against `discovered_at` | Depth | What to do | Machine-readable | Updates |
|---|---|---|---|---|---|---|
| **This platform** | 12-11 04:33 | 0 | 519 words: access, persistence, detection, attribution with Google's confidence | Two actions: audit NetScaler and rebuild, check SharePoint and rotate keys twice | JSON, STIX (12 techniques), MISP event (9 attributes) | 1 internal record |
| Google GTIG | 12-10 10:00 | **18.6 h earlier** | 8,396 words: full malware analysis, high-confidence attribution | 16 bullet points, **including appliance secrets and HA peers** | YARA, indicators | none seen |
| CERT-FR, CISA, NCSC.ch | none found | | | | | |
| Botvrij MISP feed | 12-15 06:30 | 4 days later | 50 attributes, 18 of them addresses to alert on | None | MISP event | none seen |
| MISP galaxy | no record of the name in `threat-actor` or `microsoft-activity-group` | | | | | |
| OpenCVE | the SharePoint CVE only | | No link to the actor was looked for | | | |

### E3: Ivanti cloud ITSM

First signal: Ivanti status page, 2026-12-21 03:22 UTC. This platform: discovered 12-22 04:29, live 12-22 05:08.

| Who | First published | Against `discovered_at` | Depth | What to do | Machine-readable | Updates |
|---|---|---|---|---|---|---|
| **This platform** | 12-22 04:29 | 0 | Joins vendor, two SOCs, press and later Microsoft and CCB | Rotate in order, export logs before they expire, disable the principal, review added credentials | JSON, STIX, MISP event (13 attributes) | 1 reader update on 12-23 |
| CCB Belgium | 12-22 (day) | same day, order unknown | Situation, scope, open questions | Seven steps | **Names a MISP event UUID** | none seen |
| Microsoft TI | 12-23 by its metadata, 12-22 in its URL | up to 1 day later | Full attack chain, 17 technique ids | Investigate, contain, reduce, step by step | **Hunting queries**, indicators | none seen |
| CERT-FR, CISA, NCSC.ch | none found | | | | | |
| OpenCVE | cannot hold it, no CVE | | | | | |
| MISP public feeds | none found | | | | | |

"None found" means: not in the CERT-FR alert list (I did not check its lower-level notices), not in the NCSC.ch hub posts read, and no hit in one web search per event. The CISA feed I read reaches back to 12-15 only, so for E2 the CISA result rests on the search. For the MISP feeds I searched event titles. It is not proof of absence.

## 3. What a reader gets there and lacks here

Ordered by effect on a reader.

| # | There | Page | Set aside on purpose? | Would it serve these readers? |
|---|---|---|---|---|
| 1 | Hours. NCSC.ch had E1 29 h earlier | Hub post 13320 | No. Goal 5 is "early" | Yes, but see section 5: the cause is mostly missing or once-a-day fires |
| 2 | The pointer to ready material. Microsoft has hunting queries, GTIG has YARA, CCB names a MISP event. The E2 and E3 entries never say so (`grep "YARA\|hunting quer\|MISP event"`: no hit) | E2 and E3 pages | Only the material is set aside (0001, 0008). **The pointer is not** | Yes, most of all a detection engineer. 0001 itself says such a reader "follows the cited source" |
| 3 | The complete fixed-build table. The E1 entry gives no build for .NET 3.5 or 4.6.2 to 4.7.2 | CERT-FR ALE-020 | No | Yes. An admin of such a server cannot confirm the fix from the entry |
| 4 | Full recovery steps. For NetScaler, GTIG relays rotation of local admin, directory service credentials and TLS keys, and says to stop HA sync. The E2 entry only names ASP.NET keys | GTIG, "Cleaning and Recovering Compromised Devices" | The word budget (0043) forces choices | Yes. A rebuilt appliance with old secrets stays open |
| 5 | Indicators to match | GTIG, Microsoft, Unit 42, Botvrij | Yes, 0001 | Covered by item 2 |
| 6 | Product subscription with a push on each change | OpenCVE | Partly: the computed layer does it once products are configured. The public profile has none | In an own instance, yes |
| 7 | Confidence on each relation | OpenCTI data model | No record found | Little. The entry carries one rating and the relation carries its source |

## 4. What this platform gave that no comparator did

Tested on the three events, not on the design.

| Candidate | Did it really? | Evidence |
|---|---|---|
| One current state over many publishers | **Yes, the clearest case** | E1 joins 58 sources in a 520-word main text. On 12-24 it added that Hyper-V systems had not been offered the update. None of the seven E1 pages I saved (CISA, CERT-FR, CERT-EU, NCSC-UK, Microsoft TI, Unit 42, OpenCVE) nor the NCSC.ch hub export mentions Hyper-V (word search). NCSC.ch last edited on 12-09, CISA on 12-14, CERT-FR and Microsoft TI on 12-17 |
| A changelog | **Not unique.** CERT-FR, CISA, Unit 42 and Microsoft all date their updates | Unique is only that it spans publishers and folds the change into the main text |
| Covering what CERTs left out | **Yes** | E2 and E3: no CERT-FR, CISA or NCSC.ch item found |
| Relevance to one constituency | **In one of three** | E1 reports that the canton of Neuchâtel took services offline and restored them. None of those seven pages names Switzerland (word search). E2 and E3 say nothing about Swiss exposure |
| Triage discriminator | **Not shown** | Only E3 has the line, and it relays Nomios. Microsoft's post says the same. Since 11-26: 0 of 12 critical and 7 of 33 high entries have it. Live `briefbook.json`: 4 of 20 critical |
| A reason for what was left out | **Yes** | 9 NCSC.ch advisories have no entry here, and 6 of them have a recorded reason: see section 5. No comparator says what it left out or why |
| Machine output across all three kinds of event | **Yes, in form** | All three have STIX and a MISP event. The MISP events hold links, text and CVE ids, nothing to alert on |
| Transparency of the run | **Yes, but no evidence that a reader used it** | Run records are public |
| Computed layer over configured products | **Not testable** | `config/org-profile.yaml:126` and `:215` are empty |

## 5. Speed, measured beyond the three events

**Against NCSC.ch.** I matched hub posts since 2026-11-26 to entries by CVE id. I left out the Patch Tuesday roundup and the HTTP.sys post (no entry of its own), and kept the first post per entry.

- 18 critical or high entries. By `discovered_at` this platform was first in 10, median 2.6 h earlier.
- By the time the entry was live (16 with a recorded time): first in 9, median 1.4 h earlier, more than 24 h later in 3.
- Critical only (8): first in 4, median 4.4 h **later**.
- The live figures leave out the two entries an audit found instead of a fire: Ivanti ITSM CVE-2026-126124 (100 h after the hub post) and ServiceNow (55 h). They flatter the platform.
- By `discovered_at`, 5 of 18 came more than 24 h later: Ivanti ITSM 100 h, TeamViewer 66 h, ServiceNow 55 h, NetScaler 30 h, E1 29 h. Three of the five hub posts (TeamViewer, E1, Ivanti ITSM) fall in the 72 h without a fire. The other two do not.

**Against CERT-FR.** All 8 alerts ALE-018 to ALE-025 have an entry here. For the 7 I compared by date, CERT-FR was a calendar day earlier on 3 and on the same day for 4. I did not compare Mitel.

**Left out here, published by NCSC.ch (9).** Six have a recorded reason: Node.js, XWiki, Xen Orchestra, Craft CMS, Linux netfilter, PaperCut (the December bulletin). For three, `vuln.py history` finds nothing by CVE id: PHP, Airflow, Cirrus Link. For PHP that answer is wrong: the fire of 12-18 dropped it with a reason (`runs/2026-12-18/2026-12-18T0355Z-intel.md:1904`), but the line names no CVE id. For Airflow and Cirrus Link, a word search of the run records of 12-10 to 12-13 finds nothing either.

**The official Swiss notice.** By word search, 8 of 20 entries with a matching hub post mention NCSC.ch or BACS. E1 does not.

Limits: one month, one CERT with clock times, matching by CVE id only.

## 6. What should this platform be built around?

Judgment, with the measurements above as reasons.

**Around the current state of a finding for one constituency, and the decision about it.** That means what is true today, what changed, what to do now, and what was judged and left out.

- **Not around being first.** On critical flaws the home CERT was ahead in half the cases, and it is an official voice. Speed must be good enough. A missed day costs more than anything the text can win back.
- **Not around depth.** GTIG and Microsoft have the telemetry. A 519-word retelling of an 8,396-word report helps a reader decide whether to open it. It cannot replace it.
- **Not around machine feeds.** The exports are fine as transport. Without indicators, a MISP or OpenCTI user gets context, not matches.
- **Around the joined state,** because each comparator stops at its own view and most stop within ten days. E1 is the proof. E3 shows it on a smaller scale.
- **Relevance is the promise least shown.** Two of three entries do not say what the event means for a Swiss public body. With an empty product list, that part can only prove itself in an organization's own instance.

The current design (one entry per finding, 0016, and the rendered brief, 0006) fits this. That is why the verdict is "holds".

## 7. Proposals

**P1. Say what the cited source offers.**
- Is: sources are a flat list, 58 long on E1. Nothing says which page has queries, rules, indicators or the full version table.
- Change: an optional `offers` list on a source (`queries`, `rules`, `indicators`, `versions`, `script`), shown as one line, "Ready material", and exported.
- Replaces: Detection prose that paraphrases a vendor's query, and "for example" build lists.
- Cost: one field in the schema, gate, site and exports. A few words per entry. No extra fetch, because the page is read anyway.
- Could break: a vendor page changes and the label goes stale. 0001 stays intact: no indicator is copied.
- Test: replay E1 to E3 and check that a detection engineer reaches the query, the YARA rules and the MISP event in one click.

**P2. Make the Triage line honest at the top.**
- Is: 0 of 12 critical entries have it, while 0008 and the goals sell it. E1 has usable sentences in its text (a 404 does not show a patched server, Microsoft's query also matches normal compilation), but the `triage` field is empty.
- Change: on critical and high entries, move such a sentence from Detection into Triage. Where no source gives one, leave it out as today.
- Replaces: the same sentence in Detection. Nothing is added.
- Cost: a prompt line and one verifier check. Risk: invented discriminators, which the existing rule already forbids.
- Test: recompose the 12 critical entries in scratch and count how many have a sourced discriminator. If under a third do, drop the claim from the goals instead.

**P3. Link the home CERT's advisory where one exists.**
- Is: 8 of 20 matching entries mention it.
- Change: the NCSC.ch post becomes a standard source link, matched by CVE id.
- Replaces: a second restating source where the entry already has two independent ones.
- Cost: one lookup per fire, the hub is already probed. Problem to solve: the hub page has no text body, so it can be a link but not a quoted source.
- Test: rerun the match of section 5 after two weeks.

**P4. Write the CVE id into each drop line.**
- Is: `vuln.py history CVE-2026-151113` says no fire dropped it, and a fire did.
- Replaces: product-only drop lines. Cost: a few characters. Test: the same command returns the 12-18 reason.

**Cadence.** Yesterday's review already asks the operator about a second daily fire. The comparison adds one number: three of the five delays above 24 h came from days with no fire. Making sure that a daily fire runs comes before adding a second.

## 8. Not tested

- OpenCTI's live content, Talos, and any login-only product.
- Whether readers use the exports, the run records or the drop reasons.
- Clock times for CERT-FR, CISA, CCB and Microsoft posts.
- The computed product layer.
- Accuracy of the entries against their sources. This lane compared coverage and content, not truth.
