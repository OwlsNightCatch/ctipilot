# How vulnerabilities flow through ctipilot today

Read-only map of `/home/user/ctipilot` at commit `6d3ae9145` ("cve-watch: 2026-12-27T08:21Z"), written 2026-12-27. No network, no build, no fire. "Fire" is one scheduled run. Paths are relative to the repository. `site/_site` figures come from the local build of 2026-12-27 08:55 UTC (`stat`), which somebody else made.

## 0. The five facts that matter most

1. The stream reads **three** public sources: the CVE list, CISA KEV and EPSS. ENISA EUVD, Microsoft MSRC and the GitHub Advisory Database are read only by research agents through `tools/fetch_source.py`. Nothing of them reaches the stream or its state.
2. The stream **keeps no record that met no rule**. "Records read 255" is a counter. The 255 ids are nowhere.
3. The 0 leads are **not** caused by the empty product list. The score rule waits for CISA's own assessment (automatable = yes, impact = total) and for a vendor that the store or KEV already names. On 12-27 EUVD listed 23 flaws of 9.0 or more. The stream met 0 and also reported 0 as "critical, unknown vendor".
4. The decision reverses parts of two records, both one day old: 0046 (all CVEs tracked, a second admission path) and 0049 (who sets the priority). It also collides with the standing order "The platform does not become a copy of a CVE database" (`prompts/architecture-challenge.md:38`).
5. One HTML page per CVE does not fit GitHub Pages: at 727 new CVEs a day the site would reach 1 GB in about 47 days (section 8).

## 1. Sources today

### 1a. What the stream reads

| Source | Address | Parsed in | Used for |
|---|---|---|---|
| CVE list | `https://github.com/CVEProject/cvelistV5` (`tools/vuln_sources.py:32`) | `CveList` `:253-378` (git, depth 1, `blob:none`, `diff-tree` between the last commit and now), `trim()` `:219-250`, CISA's assessment `_ssvc` `:195` | Every rule |
| CISA KEV | `raw.githubusercontent.com/cisagov/kev-data/…`, then the cisa.gov feed (`:33-34`) | `read_kev_rows` `:388` | Exploited, known vendors |
| EPSS | `epss.empiricalsecurity.com/epss_scores-current.csv.gz` (`:35`) | `read_epss` `:403` | Shown on a lead. No rule needs it |

Vendor lists (Red Hat OVAL, Atlassian, Palo Alto: `tools/vuln_vendor.py`, called at `tools/vuln.py:240-246`) and Red Hat's CVE API (`tools/vuln_sources.py:36`, `:416`, `:455`) are read only for products named in the profile. The profile names none, so they are not read today.

**How often.** Once a fire (`python3 tools/vuln.py stream`, `prompts/cti-run.md:317-323`) and by `.github/workflows/cve-watch.yml:20`, cron `17 10,16,22 * * *`, plus manual start. It runs `python3 tools/vuln.py watch` and commits to `main`. `git log -- state/cve_stream.json` shows four commits so far: 5ff5c81cc (fire 12-26), 54e342041 (v4.161), 692c3caee (fire 12-27), 6d3ae9145 (watch, 12-27 08:21 UTC). 08:21 is no cron time, so that was probably a manual start. The Actions run list was not checked (no network).

### 1b. ENISA, Microsoft, GitHub

| | In the stream? | Existing parser in `tools/fetch_source.py` | `sources/sources.json` |
|---|---|---|---|
| ENISA EUVD | no | `ENISA_EUVD_API_BASE` `:2450`, `enisa_euvd_window` `:2546` (9.0 and up plus the exploited listing), `_euvd_row` `:2509` (id, cves, score, vendor, products, published, updated, exploited_since, summary, ref), `enisa_euvd_vendor` `:2589`, `enisa_euvd_advisory` `:3285` | `enisa-euvd` `:1166` essential, api, A. `euvd-exploited-vendor-watch` `:8697` standard, 33 vendor names |
| Microsoft | no | `MSRC_CVRF_BASE` `:5744`, `MSRC_SUG_BASE` `:5745`, `msrc_own_changes` `:6269` (own CVEs released or revised in 7 days, without Azure Linux and Chromium), `msrc_recent` `:6195`, `msrc_cve` `:5779`, `msrc_release` `:5873`, `msrc_triage` `:5983` | `msrc-update-guide` `:4801` essential, api, A. `msrc-blog` `:2222` |
| GitHub Advisory Database | no | `GHSA_API` `:3659`, `ghsa_rows` `:3662`, `ghsa_advisories` `:3720` (reviewed only, one severity, at most 100, falls back to the HTML listing), `osv_vuln` `:6406` | `github-advisory` `:1378` standard, bridge, B |

- All three are active research sources with working structured parsers. A stream can call these functions instead of new code.
- EUVD goes furthest: `tools/plan_sweep.py:1184` reads its window in every fire and prints it into S1's slice (`:1381`). S1 triages it by hand. `probe.json` keeps the listed ids so that the next fire knows them (`:437-464`).
- Limits to plan for: the unauthenticated GitHub API "allows 60 calls an hour per address and the container's egress shares one, so it answers 403 on some fires" (`tools/fetch_source.py:3697-3700`), and its HTML fallback has no CVSS score. A GHSA record can lack a CVE id (`"cve": str(x.get("cve_id") or "")`, `ghsa_rows`), while the stream's key is the CVE id.
- "GitHub pages" in the decision is ambiguous: the Advisory Database, or the security pages of single repositories. No list of repositories to watch was found.
- Microsoft was measured and rejected for the computed layer: "They added no CVE and no exploitation in 90 days … Look again when one reaches KEV more than two days later" (`docs/vulnerability-layer.md:446`, ADR 0051). That spoke about Microsoft as a source of *new CVEs*. Its exploitability rating and "exploited" flag were not the question.
- NVD was rejected too: product data for 47 of 893 CVEs (`docs/vulnerability-layer.md:445`).

## 2. What is kept

**Only what met a rule.** In `read()` a record stays in memory only when exploited, scored or dropped earlier (`tools/vuln_stream.py:257-258`). The rest becomes a count: `read = len(blobs)` (`:271`), written as a `reads[]` row by `counted()` (`:539-543`). `docs/vulnerability-layer.md:95`: "There is no list of all records read, about 830 a day. OpenCVE is made for that." `:450` lists "A list of every record read" under "Not built".

| File | Holds | Size now | Covers | Limit |
|---|---|---|---|---|
| `state/cve_stream.json` | leads (0), carried leads, `reads[]` (2 rows), unknown vendors (6 rows, all of 12-26), source states, holes, cursor, KEV day of CVEs on file | 15,016 bytes | leads and unknown vendors 14 days (`KEEP_DAYS`, `vuln_stream.py:40`), reads 90 days (`:39`) | 15 leads a fire (`CAP`, `:38`), 10 ids per vendor and day (`tools/merge_state.py:815`) |
| `state/cve_history.jsonl` | one line a CVE: what a fire decided and why. 336 CVEs, 435 events, all `dropped/borderline`, 5 with `facts` | 140,597 bytes, 418 a CVE | 2026-07-03 to 12-27 | none. ADR 0050:19 expects 5,000 CVEs and 3 MB a year. The site loader stops at 16 MiB (`site/cve_stream.py:39`, `site/cve_history.py:99`) |
| `state/cves_seen.json` | CVEs that entries name: 1,979 | 688,062 bytes, 348 a CVE | whole store | none |

A lead holds per CVE: id, title, published, cvss, exploited, automatable, impact (`flaw()`, `tools/vuln_rules.py:92-99`) plus epss.

**The numbers on the site** come from `reads[]`, summed by UTC day in `_days()` (`site/cve_stream.py:156-170`), with the columns of `_COLS` (`:402`) and `_reads_table` (`:405`). "255 / 0 / 0" for 12-27 is the fire's row (03:56 UTC). The watch at 08:21 read 89 more, so the page now shows 344. 12-26 has no row, because the field arrived after that fire (v4.161).

## 3. The rules today

### 3a. Rules that make a lead (they work with an empty profile)

| Rule | Condition | Where in `tools/vuln_stream.py` |
|---|---|---|
| `exploited` | in KEV, or CISA's assessment says exploitation = active. Any vendor, newly so | `:137-140`, judged `:221-225` |
| score rule | `cvss >= 9.0 + network + no-privileges + no-user + automatable + total + known-vendor` | text `:44`, `scored()` `:143-147`, judged `:226-233` |
| returned | a dropped CVE is now exploited, has a public exploit, or meets the score rule | `:212-220`, `news()` in `tools/vuln_history.py:114-127` |

- "CISA's own word is needed, a vector does not stand in for it" (`:144`).
- Known vendor: named in `affected_products` of an entry or in KEV (`class Known`, `:113-129`).
- Browsers and phones are left out of the score rule (`_MOBILE`, `:49-51`).
- A flaw whose record names no product goes to `nameless`, one at an unknown vendor to `unknown`. Neither becomes a lead.

### 3b. Rules over the configured products

Eight default rules (`tools/compose_prompts.py:110-119`), used only when the profile names a product: two `advisory` (affected + exploited, affected + exposed + CVSS >= 9.0), five `analyse`, one `ignore`. They decide in `tools/vuln_rules.py:68-89`. Profile today: `attack_surface.components: []` (`config/org-profile.yaml:213-217`), `watchlist.products: []`, `vulnerability_layer.rules: []` (`:337-342`). So: no product, no advisory.

### 3c. Why both fires got 0 leads

- **12-26:** six flaws met the full score condition, all at vendors nobody here had named. `work/2026-12-26T0355Z-intel/cve-stream.json`: "6 critical flaws at 6 vendors that neither the store nor KEV names are no leads: Shenzhen Landray, Govee, remix-run, minthcm, monoscope-tech, BiJetSoft".
- **12-27:** 255 records, nothing newly exploited (KEV additions 0), none passed `scored()`. The five history events of that day show `cisa: null, auto: null, impact: null`: CISA had not assessed them. It was also a quiet Sunday after a holiday (255 against about 830 a day).
- The same morning EUVD gave S1 23 records of 9.0 and up, 21 of them unknown to the store (`work/2026-12-27T0355Z-intel/slice.S1.md:183`), such as Apinizer CVE-2026-160191 (9.8) and Solace PubSub+ CVE-2026-146900 (9.9).
- A high score alone misleads as well: S1 noted for Solace "vendor says DoS only, web transport off by default" (`work/2026-12-27T0355Z-intel/findings.S1.yaml:152`).

### 3d. Is there a list of well-known products?

**Not as a gate.** Four lists exist for other purposes:

| List | Size | Used for |
|---|---|---|
| `config/product-names.yaml` | 24 products (14 with a tested version rule), 99 vendors | Ids, names, version matching. Windows Server, Exchange, SharePoint, FortiOS, PAN-OS, NetScaler, vCenter, ESXi, RHEL 9, Cisco ASA, BIG-IP, Tomcat, TYPO3, Grafana, PaperCut, Jira, SEPPmail, Veeam and others |
| `site/product_classes.yaml` | 25 classes, 845 match terms (network-edge 95, web-cms 58, web-app-server 55 …) | Threat model (`site/threat_landscape.py:34`, `:82`), profile validation |
| `entities/registry.yaml` | 1,115 products | Entity links |
| `euvd-exploited-vendor-watch` in `sources/sources.json:8697` | 33 vendors | One research source |

`tools/vuln_names.py` has no list of its own. ADR 0054:35 rejected product classes as a yardstick: "it has 25 classes, so nearly every product falls in one and it separates nothing". The new rule needs its own list. `config/product-names.yaml` is the closest start.

## 4. The two paths today

### 4a. Lead path (an agent judges)

1. Phase 0: `vuln.py stream` writes `work/<run-id>/cve-stream.json` (`prompts/cti-run.md:317-323`): "A lead is a record to research, never a finding."
2. Phase 1: the open lead ids go into S1's brief (`:367`, table row `:373`).
3. Phase 2: the main agent decides (`:447`): "A lead passes PD-11 or is dropped. Its score never admits it, lowers the bar or raises a priority by itself." A drop is recorded with `stream-drop` (`:450`).
4. Phase 5: `stream-close` (`:702-708`). The gate warns about a lead without a disposition (`tools/check_run.py:4334-4340`).

ADR 0046:13: "it passes PD-11 and the verifier like any candidate, and 0028 stands, so no score admits an entry."

### 4b. Advisory path (a rule admits, no triage)

1. `vuln.py advisories <run-id>` (`prompts/cti-run.md:325-331`, `tools/vuln.py:619`) writes `work/<run-id>/advisories.json`.
2. S6 and S7 research it (`:403-405`), the main agent composes it by `prompts/computed-advisory.md`, the verifier reads it like every entry.
3. `prompts/cti-run.md:455`: "Computed advisories are no candidates … No step here drops one." PD-11 names it as the "One exception to the gate" (`:104`).
4. The entry carries `rule_advisory` (`docs/pipeline.md:1232-1249`, schema `site/content_model.py:1306-1325`). The gate FAILs an id that this fire's file does not hold (`tools/check_run.py:4343-4390`).

**Who sets the priority: the tool.** `tools/vuln_rules.py:205-210`: "`high` when somebody exploits one of the flaws, or the rule asks for exposed and a score of 9 or more", else `notable`. `prompts/computed-advisory.md:5`: "You compose it, you do not triage it. Never judge its relevance, leave it out, merge it with another, or change the rule, the computed answer or the priority." `:24`: "**Priority** is the file's `priority`. Only when the sources show that the flaw meets the `critical` bar on its own does the entry become `critical`."

### 4c. What must change for "the agent only renders the entry and decides priority"

Most of the path exists. The new parts are who sets the priority and an admission rule that needs no configured product.

| Change | Places |
|---|---|
| Priority goes to the agent | `priority()` and its use in `advisories()` (`tools/vuln_rules.py:150-210`), tests `tools/test_vuln.py:458`, `:1125`, `:2072-2073`, `prompts/computed-advisory.md:5` and `:24`, `docs/vulnerability-layer.md:243-245`, `docs/pipeline.md` § Rule advisory, `.claude/agents/cti-verification.md:97` and `prompts/verification.md:24` (check the wording) |
| A second admission rule without a profile product (CVSS above 9.0 at a well-known product) | New rule in the stream. `advisories()` today needs a configured component with an affected version (`Estate`, `tools/vuln.py:163-180`, `decide` `tools/vuln_rules.py:80-84`), so it cannot be reused as it is |
| The entry block | `rule_advisory` requires `component` ("the name in the profile") and an id `adv-<8 hex>` (`site/content_model.py:1320-1321`). A flaw of a well-known product has no component |
| PD-11 and the drop rules | `prompts/cti-run.md:104`, `:447`, `:455`, `CLAUDE.md` § Hard rules ("The one path beside the gate is an advisory that the organization's own rule made over its own configured products") |
| The list of well-known products | does not exist (3d) |

**Volume of a 9.0 rule.** ADR 0046:22 measured "Every flaw of CVSS 9.0 over the network without login: 39 a day, and most concern products nobody here writes about." The current rule gave 9.8 leads a day in a 30-day replay (`docs/vulnerability-layer.md:105`). EUVD records of 9.0 and up per fire in December (`work/*/probe.json`): 69, 96, 55, 16, 16, 23. Replay the list of well-known products against past days before the rule is fixed.

## 5. Is there a vulnerability research agent?

No. Two named sub-agents exist: `cti-research` and `cti-verification` (`ls .claude/agents`).

- S1 works the leads beside all its other sources: "National-CERT and CISA emergency advisories, vendor PSIRTs, KEV additions, CVE stream leads, ENISA EUVD, public PoC and exploit research" (`prompts/cti-run.md:373`). Its instruction (`.claude/agents/cti-research.md:71`): "Each lead is … a pointer, not a finding … Return an item when it clears the relevance bar on its own facts, never for its score."
- S6 and S7 work computed advisories (`.claude/agents/cti-research.md:207`): "You do not judge whether it matters."
- The brief of 12-27 said "CVE stream: 0 open leads this fire" (`work/2026-12-27T0355Z-intel/spawn.S1.md:7`), so no agent has worked a stream lead in production.

## 6. Standing order and decision records

**The order** stands in `prompts/architecture-challenge.md:38`, among three that "are not open at all": "The platform does not become a copy of a CVE database." The same words stand in `work/architecture-challenge-2026-12-26/spawn.common.md:42`. Not found in `CLAUDE.md`, `docs/goals.md`, `docs/adr/` or `.claude/memory/` (`grep -i "cve database"`). Close to it: "List every CVE of every product" in the column of what entries do not do (`docs/vulnerability-layer.md:53`), "A CVE in the layer gets no entry because it stands there" (`:59`).

The operator can lift the order. The text must then change in the same commit, and it is worth asking what remains of it: all CVEs *tracked* in data, or all CVEs *shown as pages*.

| ADR | What the decision does to it | Its own "Reopen when" |
|---|---|---|
| 0046 fixed rules give leads | **Changed.** Rejected "Every flaw of CVSS 9.0 …: 39 a day" (`:22`) and "Entries written from the stream without research" (`:26`) | "Over four weeks fewer than one lead in 20 becomes an entry or an update, leads are carried over for more than a week in a row, or the audit finds a critical flaw with a CVE record that the rules could have named." |
| 0049 a rule admits an advisory | **Reversed on priority** (`:15`). Rejected "A priority chosen by the agent: the same rule would then give different priorities on two days." (`:29`) | "Advisories wait for a page in more than one of five cases over a month, ten a fire are not enough for a week, or an entry of this kind turns out wrong twice in three months for a reason its record did not show." |
| 0028 a drop names its precondition | **Changed.** Rejected "Admit every flaw of CVSS 9.0 or more: a high score alone says nothing about urgency here." (`:22`) | "The audit's item 16 still finds critical or high items that were dropped first, or finds the warning wrong on new fires." |
| 0017 volume follows relevance | **Touched.** A second path beside PD-11 | "when the audit's sweep finds critical or high items missing in two weeks in a row. The gate itself is a hard invariant." |
| 0044 computed layer beside the entries | **Touched.** "They do not cover every CVE of every product, and they should not" (`:9`) | "The CVE list stops carrying version ranges …, an organization reports after three months that keeping versions costs more time than the layer saves, or step two wants the output on the site or in a fire." |
| 0050 history of a dropped CVE | **Touched.** Its size estimate no longer holds if every CVE gets a line | "Returned leads come more than once a day for two weeks, none of ten in a row becomes an entry or an update, or a flaw that a fire dropped is exploited and did not return." |
| 0051 vendor lists | **Touched.** Rejected Microsoft's monthly files (`:21`) and vendor feeds as an alarm (`:22`) | "A profile names RHEL 10, a flaw reaches KEV more than two days after Microsoft calls it exploited, or a list is unread for a week." |
| 0052 run between fires | **Touched** if the watch reads more sources | "The ruleset of `main` refuses the job, its commits collide with fires more than once a week, or the platform runs at least hourly." |

Not touched: 0030 (a list of well-known products is no attack surface, but it must not look like one), 0045, 0055, 0056. 0027 (the critical bar) stays valid for an agent that decides the priority.

None of these reopen conditions has been met by evidence I found. The reason for the change is the operator's decision, so the new record should say that. Process: `.claude/rules/decision-records.md` (new record in the same commit, `tools/adr.py new --supersedes`) and `.claude/rules/prompt-editing.md` (banner and CHANGELOG).

## 7. The site

| View | Path | Code in `site/build.py` | HTML files | Size |
|---|---|---|---|---|
| CVEs | `/cves/` | `render_cve_list_page` `:6333` | 1 | 2,176,919 bytes (189,478 gzipped), 2,241 rows |
| CVE stream | `/stream/` | `render_stream_page` `:6499`, body `site/cve_stream.py:494-567` | 1 | 15,677 bytes |
| CVE with an entry, or named in one | `/entities/<CVE>/` | `render_entity_page` | 1,969 (1,646 + 323) | average 39,749 and 16,714 bytes |
| CVE known only as a lead or drop | `/entities/<CVE>/` | `render_history_page` `:6477`, body `site/cve_history.py:445` | 272 | average 15,012 bytes |
| Old addresses | `/cves/<CVE>/` | `render_redirect_page` | 2,241 redirect stubs | about 405 bytes each |
| Open leads on the landing page | `/` | `cve_history.render_landing`, called `:15291` | | |

All `/entities/CVE-*` folders: 77,542,148 bytes, 19% of the site. Data files: `cve-history.json` 1,773,106, `cves.json` 1,341,116, `cves.csv` 749,868, `cve-stream.json` 2,629 bytes. Whole site: 412,417,254 bytes = 393 MiB in 11,538 HTML files (`du -sb`).

**By the way, the open question about site size:** the same folder is 393 MiB by file size and 488 MiB by blocks on disk (`du -sm`). The build prints the first. A count of 476 MB may be the second kind, on an older build. Not verified.

**The text on top of `/stream/`** (`site/cve_stream.py:499-502`): "CVE stream. **Computed from public CVE records, not reviewed.** Rules pick leads from new and changed CVE records. Each fire checks them, and only a lead that meets the same bar as every finding becomes an entry in the brief. A published entry has passed research and verification by agents, not a human."

**The text on top of `/cves/`** (`site/build.py:6439`): "Every CVE a finding names, and every one that was raised as a lead or dropped, the last change first. A CVE's page says why. New leads stand in the CVE stream." plus a sentence on KEV days.

**What a merged "Vulnerabilities" view touches**

- Navigation: desktop `site/build.py:2037-2038`, mobile `:2081-2082` (labels "tracked" and "leads, not reviewed"), breadcrumbs `:6493`, `:6513`, `:13117`.
- Links to `/stream/`: landing (`site/cve_history.py:513`), `/cves/` (`build.py:6439`), feeds page (`:7859-7861`), entry pages admitted by a rule (`site/cve_stream.py:483-491`), about pages, `llms.txt` (`:14318`, `:14329`). Outside the menu five built pages link it, 2,334 link `/cves/`.
- Old addresses `/stream/` and `/cves/` need a redirect (`render_redirect_page`, `:11384`).
- Data contract: `site/data_keys.json:25-42` fixes the keys of `cve-history` and `cve-stream`.
- Tests: `site/test_cve_pages.py` (run by `site/test_build.py:4155`), `site/test_build.py:1251`, `:1944-1945`, `:3226`, `:3445-3456`, `:4053-4153`, `:4234-4343`, `site/browser_check.js:113`.
- Docs: `docs/vulnerability-layer.md:90-95`, `docs/architecture.md:79-86`, `:349-368`, `docs/operating.md:157-187`, `:328`, `docs/pipeline.md:1165-1204`, `docs/private-deployment.md:102`.

## 8. Volume

**Records a day.** Our own rows cover one day: 12-27 with 344 (255 + 89), a holiday Sunday. Measured elsewhere in the repository:

| Figure | Per day | Source |
|---|---|---|
| CVEs published, 90 days: 54,828 | 609 | ADR 0051:9 |
| CVEs added, 30 days: 21,797 | 727 | ADR 0046:9 |
| Records read, new and changed | about 830 | `docs/vulnerability-layer.md:95` |
| Changed records, 30 days: 32,999 | 1,100 | `docs/vulnerability-layer.md:101` |

The whole CVE list held 454,184 records on 2026-12-26 (`work/platform-review-2026-12-26/impl/T1.md:6`).

**One year of every new CVE.** Inputs: 418 bytes a line (measured, history file), 307 bytes for a compact row with id, dates, vendor, product, title, score with vector, CISA fields and sources (my sample row for Solace), 15,012 bytes a page (measured average of the history-only pages), 971 bytes a table row (2,176,919 / 2,241).

| | 609 a day | 727 a day | 830 a day |
|---|---|---|---|
| CVEs a year | 222,285 | 265,355 | 302,950 |
| State at 418 bytes | 93 MB | 111 MB | 127 MB |
| State at 307 bytes | 68 MB | 81 MB | 93 MB |
| One page each | 3.3 GB | 4.0 GB | 4.5 GB |
| One table on one page | 216 MB | 258 MB | 294 MB |

- The build warns at 700 MiB because "GitHub Pages stops at 1 GB" (`site/build.py:14354-14357`). With page, stub, table row and history data (17,179 bytes a CVE) the site grows by 12.5 MB a day at 727 CVEs. From 412 MB that is **47 days** to 1 GB, before the normal growth of 41 to 56 MiB a month.
- The history loader stops at 16 MiB: at 418 bytes that is about 40,000 CVEs, or 55 days at 727 a day.
- One state file is rewritten by up to four commits a day (one fire, three watches). A file of this size makes the repository grow with each. Files split by day or month avoid that.
- What fits: keep every CVE as a compact row in files split by month, give a page only to CVEs with an entry, a lead or a decision (as today), and load the table in parts from data files. This is my conclusion, not something the repository states.

## 9. Broken, untested, contradictory

**Tests.** `python3 tools/test_vuln.py 2>&1 | tail -5`, three times: `127/127 passed` each time. `site/test_cve_pages.py` and `site/test_build.py` were not run (the second builds a site in a temporary folder).

1. **Critical flaws disappear without a number.** A flaw that CISA has not assessed is counted only when its vendor is known (`tools/vuln_stream.py:259-261`, message `:275-276`). At an unknown vendor it appears nowhere. On 12-27 `/stream/` showed "Critical, unknown vendor: 0" while EUVD listed 23 at 9.0 and up. For "ensure that all possible vulnerabilities are tracked" this is the first gap to close.
2. **CVSS 4.0 loses to 3.1.** `ve.score` takes 3.1 before 3.0 before 4.0 (`tools/vuln_engine.py:666-677`), on purpose. CVE-2026-160417 stands at 7.4 in our history and 9.1 in EUVD. `ghsa_rows` does the opposite and takes 4.0 first (`tools/fetch_source.py:3662`). "CVSS above 9.0" needs one definition before three more sources arrive.
3. **Two tracks judge the same flaws.** The stream and S1's EUVD window share no state. A flaw can stand as 0 leads in one and as a borderline drop in the other (Apinizer, 12-27).
4. **The documentation is behind.** `docs/vulnerability-layer.md:116` says the watch "runs on a schedule only when the operator adds the workflow", ADR 0052:13 calls it a patch, and `docs/operator-patches.md:143` still explains how to apply it. The workflow is in the repository and has run once.
5. **The path is unproven.** Two fires and one watch have used the stream, with 0 leads in total. `stream-drop`, carried leads and the return of a dropped CVE have run in tests only. The same holds for computed advisories (no product, so none).
6. **12-26 looks odd on the page:** six critical flaws at unknown vendors without ids and no row of reads, because that fire ran before v4.161.
7. **`/cves/` is one page of 2.2 MB** with 2,241 rows. It cannot carry more rows without another way of loading.
8. **"Known vendor" is a weak test for "well-known product".** By my local call of `Known` with the store alone, Solace is unknown and Danfoss AK-SM is known: it says what was written about, not what is widely used.

## Open questions for the operator

1. Does "The platform does not become a copy of a CVE database" fall, or does it now mean "all CVEs in the data, pages only for those with a decision"?
2. Which products are "well known"? Is a list like `config/product-names.yaml` (24 products, 99 vendors) the right start, and who maintains it?
3. "CVSS above 9.0": at or above 9.0 or strictly above, which CVSS version, whose score, and before CISA has assessed the flaw?
4. "GitHub pages": the Advisory Database, or the security pages of named repositories?
5. When the agent decides the priority of an entry that a rule admitted, may it be `routine`, so that the entry exists without weight in the feed?
