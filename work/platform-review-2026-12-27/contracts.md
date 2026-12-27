# Contracts of the vulnerability stream (Wave 3)

> **Commander's amendments, 2026-12-27. They win over the text below.**
>
> 1. **Operator decision D17** (`decisions.md`): the entry rule covers only products where the defender has to act. Each family in `config/well-known-products.yaml` carries `admits: entry` or `admits: lead`. `browsers` is `admits: lead`. `entry_rule(row)` returns a value only for a family that admits entries. A row of a lead-only family that would have met the entry rule meets the lead rule instead, with the rule name `known-product`. The page prints the mark beside each family. The builder of set C looks at each other family with the operator's test ("is there something to do for the defender, or knowledge that is relevant to defend") and proposes in the return which further products update themselves and should be leads, with the replay number for each proposal. It changes only `browsers` without the commander's word.
> 1a. **Operator decision D19** (`decisions.md`) replaces the mark `lead` of amendment 1: the marks are `admits: entry` (a score of 9.0 or more or exploitation makes an entry) and `admits: exploited` (only exploitation makes an entry, a score alone makes a lead named `known-product`). Browsers, Microsoft 365 Apps and Apple's macOS, iOS and iPadOS carry `exploited`. The mark may be set on one product inside a family. SharePoint Server stays `entry`. A service the vendor runs and patches alone never matches.
> 1b. **Operator decision D22** (`decisions.md`): every family of the list carries `exploited`, and only Microsoft SharePoint Server keeps `entry`. The seed admits nothing. Replay: 34 findings and 7 new entries in 30 days with exploitation only (85 and 33 before).
> 1c. **Operator decisions D23 and D24** (`decisions.md`) replace amendments 1, 1a and 1b where they speak of marks: there is no mark `admits` and no product with a treatment of its own. Rules live in `config/vulnerability-rules.yaml` (name, `when`, `then`), the list of well-known products holds only named groups, and the code holds no rule, no threshold and no product name. The design of that file is `spawn.w3-rules.md`. The watchlist of the profile goes and `attack_surface` takes its place.
> 2. **§ 12 question 1:** accepted. A public exploit makes a lead only at a well-known product. As worded it gives about 70 leads a day against a bound of 30 a fire.
> 3. **§ 12 questions 3 to 8:** accepted as recommended (the `mismatch` disposition, the names left out, the family "management", the bounds of 8 and 30 as guides, the seed of 30 days, GitHub without a token).
> 4. **§ 12 question 2:** the operator has the numbers. `vuln.py replay` runs on the built code before the release. Above 3.0 findings a day the rule ships switched off.
> 5. Wave 2 (v4.165) lands before this wave. It adds the kind `outage`, the change kind `withdrawn` and the age rule for change lines, the key `deployment.notify`, and removes the audit's trim step. Match on quoted text, not on line numbers.

Design lane `w3-design`, 2026-12-27. Basis: `brief.md` § 5, `decisions.md` D1 with Q1, Q2, Q3, Q8, Q9, Q10, `review/vuln.md`, and two replays over the live CVE list (§ 10). Implementers build from this file. Where it names a function, that function exists today unless it says **new**.

## 0. The shape in one picture

```
CVE list ─┐                              state/cves/<day>.jsonl        facts, one row a CVE
KEV ──────┤                                      │
EPSS ─────┤   tools/vuln.py stream | watch       ├─► status(row) ◄── state/cve_history.jsonl   decisions
EUVD ─────┼──► read, merge into rows, 2 rules ───┤                ◄── entries/                 publications
Microsoft ┤                                      │
GitHub ───┘                                      └─► site: data/vulns/*.json, /vulnerabilities/
                      │
                      └─► work/<run-id>/cve-stream.json + slice.S8.md ─► cti-research S8 ─► main agent
                               due[]   entry rule, composed, never triaged
                               leads[] lead rule, relevance gate decides
```

**Three stores, one meaning each.** A row holds what public records say. The history holds what this platform decided. An entry holds what it published. The status is computed from the three and stored nowhere. Reason: record 0050 already refuses a copy of what an entry says, because a copy drifts. It also means that a decision rewrites no old row file.

**Two findings of the replay change the design.** Read them first.

1. The lead rule as `brief.md` words it ("a public exploit") gives 71 leads a day, not a list one agent can work. § 4 narrows that one word. The commander decides (§ 12, question 1).
2. The entry rule gives 2.9 to 3.0 findings a day with the list of § 5, of which 1.4 to 1.5 a day are not in the store. That is at the operator's limit of three, not clearly below it (§ 12, question 2).

## 1. The row

One JSON object a line, compact separators, UTF-8. A key without a value is left out. Every string passes `vuln_sources.safe`.

| Key | Type | Source | Meaning |
|---|---|---|---|
| `id` | text | CVE list, else GitHub | `CVE-…`, or `GHSA-…` for an advisory without a CVE (§ 3) |
| `pub` | day | CVE list `datePublished`, else GitHub `published_at` | Decides the file |
| `seen` | day | tool | First read that made the row |
| `mod` | day | CVE list `dateUpdated`, else GitHub `updated_at` | The newest version read |
| `vendor` | text, 60 | first affected product, or the one on the list of § 5 | As the record writes it |
| `product` | text, 80 | same | Same |
| `more` | number | CVE list | Further affected products, left out at 0 |
| `title` | text, 120 | CVE list | As the record writes it |
| `score` | `[number, version, by]` | below | `[9.8, "3.1", "cna"]` |
| `way` | text of 3 | the vector of that score | AV, PR, UI: `"NNN"` is network, no login, no user |
| `exploited` | `{"by": [...], "since": day}` | KEV, CISA, EUVD, Microsoft | `by` from `kev`, `cisa`, `euvd`, `msrc` |
| `poc` | list | CISA, author, references | `by` from `cisa`, `cna`, `ref` |
| `auto`, `impact` | `yes`/`no`, `total`/`partial` | CISA's assessment | Shown, no rule needs them |
| `ref` | URL, 200 | `trim()` | The vendor's advisory. Also the grouping key |
| `src` | list | tool | Who named it: `cve`, `kev`, `epss`, `euvd`, `msrc`, `github` |
| `known` | family key | § 5 | Left out when no family matches |
| `rule`, `rule_at` | text, day | § 4 | The rule it met first and when |
| `same_as` | id | tool | A `GHSA-…` row that later got a CVE |
| `gone` | day | CVE list | The record was rejected. The row stays |

EPSS is not in the row, because it changes for every CVE every day and would rewrite every file. It stays on leads and due findings, as today.

**A row is written when one of its keys other than `seen` and `mod` changes.** The replay read 2,204 changed records a day. 871 of them changed a key of the row. The rest are re-exports. An old CVE gets its first row on the same test: its record before the change (`CveList.records(..., at=base)`, as today) gives another row than now. That is 937 old CVEs in 30 days, not 10,800.

### Score: one definition (Q8)

`vuln_engine.score()` is the only place. It returns `{score, vector, by, version}`.

1. The record's own publisher (`cna`), its newest CVSS version: 4.0, 3.1, 3.0, 2.0.
2. Else CISA (`cisa`), same order.
3. Else EUVD (`euvd`).
4. A `GHSA-…` row: GitHub is the publisher (`cna`), same order.

Never the highest of several. "9.0" means 9.0 and up. For a product of the profile the vendor's own list still comes first (`vendor`, record 0051). The change is the tuple `versions` in `vuln_engine.score`, today `("CVSS:3.1", "CVSS:3.0", "CVSS:4.0")`, plus the fallback `euvd`. It also moves the word `cvss` of the profile's rules, so that the platform has one score. `fetch_source.ghsa_rows` already takes 4.0 first. The row says whose score and which version, and the site prints it: "9.3 (CVSS 4.0, the record's author)".

Measured over 30 days: 840 of 1,733 new scores of 9.0 and up exist because 4.0 counts. EUVD's fallback decided no row: all 1,714 EUVD records of 9.0 and up stood in the CVE list, 1,711 with a score of 9.0 and up there as well. The fallback stays because Q8 orders it. It costs nothing.

### Status

**New** `vuln_rows.status(row, events, held, open_ids)`, used by the tool and by the site:

| Status | First line that holds |
|---|---|
| `entry` | An entry has the id in `cves[]` |
| `lead` | The last deciding event is `lead`, `returned` or `admitted`, or the id waits in `cve_stream.json` |
| `dropped` | The last deciding event is `dropped` |
| `tracked` | Everything else. An id that only a text names is `tracked` with `named_in` |

`rule` says what set it: `entry:score`, `entry:exploited`, `lead:exploited`, `lead:public-exploit`, `lead:score`, `lead:returned`, `lead:own`. A row that met no rule has none. A finding that the entry rule admitted and that no fire has composed yet has the status `lead` and the rule `entry:…`, and the site says "will be published".

`cve_history.site` states (`entry`, `lead`, `dropped`, `named`) map one to one. `named` becomes `tracked` plus `named_in`.

## 2. The files

| File | Holds | Written by | Size |
|---|---|---|---|
| `state/cves/<YYYY>/<YYYY-MM-DD>.jsonl` **new** | Rows of CVEs published on that day, from the first day on (`FIRST_DAY`, § 11) | `stream-close`, `watch`, `seed` | 679 rows and 216 KB a day, 958 KB on the largest day |
| `state/cves/older/<YYYY-MM>.jsonl` **new** | Rows of CVEs published before `FIRST_DAY`, by month of publication | same | About 940 rows a month in all |
| `state/cve_stream.json` | Kept. Cursors, sources, `reads[]`, leads of 14 days, `due[]`, what is carried, `kev` | `stream-close`, `watch` | under 200 KB |
| `state/cve_history.jsonl` | Kept. One new event kind, `admitted` | as today | grows by about 5.5 MB a year |

**Split by day of publication**, sorted by number inside a file. Reason: the path follows from the row alone, so no index is needed, and new CVEs fall into the newest files. A split by month would rewrite 7 MB in every commit. A split by id range would touch far more files, because the ids of one day are spread over many ranges.

**Measured** on 21,974 rows: 327 bytes a row, 44 bytes compressed. That is 7.2 MB a month and about 87 MB a year (12 MB compressed). One daily fire rewrites 13 files and 2.1 MB on average, 5.2 MB at most, about 290 KB compressed. Three watch runs beside it stay under 1.2 MB compressed a day together. `work/` holds 719 MB today, so this is not the file set that decides the size of the repository. Look again when `state/cves/` passes 200 MB.

**`state/cve_stream.json`, changes.** `version: 2`. `unknown_vendors` goes: each such flaw is now a row. **New** `due[]`, with the shape of § 6. **New** `cursor.euvd`, `cursor.msrc`, `cursor.github` (each the time of the last good read), and the same three under `sources`. `reads[]` gains `rows` (rows written) and `due`. `_state()` reads version 1 and fills the new keys, so the first call after the release needs no migration step.

**`state/cve_history.jsonl`, changes.** `admitted` joins `ORDER` and `DECIDES` in `tools/vuln_history.py`, `why` is `score` or `exploited`. `load()` accepts a `GHSA-…` id. `facts.scored` keeps its name and now means the score clause of § 4. To keep old drops quiet, `news()` answers `critical` only when the drop's `facts.score` is null or under 9.0. Record 0050 splits the file at 10 MB by the year of the CVE id. At the new pace that is due in less than two years.

**Merge.** `tools/merge_state.py` takes a **new** path pattern `CVE_ROWS_RE = state/cves/(?:\d{4}/\d{4}-\d\d-\d\d|older/\d{4}-\d\d)\.jsonl` beside `THREAT_RECORD_RE` (lines 940 and 974). `merge_cve_rows(base, ours, theirs)`: union by `id`. For an id on both sides: the text and score keys of the side with the later `mod` win, `seen` is the earlier, `src`, `exploited.by` and `poc` are unions, `exploited.since` the earlier, `rule` with the earlier `rule_at`, `gone` and `same_as` stay once set. The output is sorted by number, so both directions give the same bytes. `merge_cve_stream` drops `unknown_vendors`, joins `due[]` like `leads[]`. The merge workflow calls `merge_state.py resolve` and needs no change.

**Site loader.** The 16 MiB stop holds for one file. The largest day has 958 KB. The loader reads the day files of 90 days (about 20 MB) and `older/` (small), each with a stop of 4 MiB. A damaged file is announced, its day says "could not be read", and the build goes on.

**Paths that must learn `state/cves`:** `publish_run.py` `FIXED_PATHS` (line 73), `watch --paths` (`vuln.py:1103`), `fork_sync.emptied` (line 913, answers None, so `init` removes the files: a test must prove it). `config/fork-manifest.yaml` covers `state/` as `instance` already.

## 3. Six sources, one row

**New** module `tools/vuln_feeds.py` holds the three adapters. It calls the parsers of `tools/fetch_source.py` for the shape of a record and `vuln_sources.fetch` for the request, because `fetch_source` sends a browser name and the stream sends `vulnerability-records-reader/1`. Each adapter returns `{id: partial row}` or raises `SourceError`. No adapter decides anything.

| Source | Reached from this sandbox | Request | What exists | What it lacks |
|---|---|---|---|---|
| CVE list | yes, HTTP 200 | git, as today | `CveList`, `trim()` | `trim()` drops references tagged `exploit` (author and CISA) and the author's `exploits` text. Both feed `poc` |
| CISA KEV | yes, 206 on a range | whole file | `read_kev_rows` | nothing |
| EPSS | yes, 302 to the file of the day, then 200 | whole file | `read_epss` | nothing |
| EUVD | yes, 200 | `/api/search`, 100 a page | `enisa_euvd_window`, `_euvd_row` | It asks for 9.0 and up only, and takes exploitation from a listing that returns 8 rows. The search accepts `exploited=true` and returned 43 rows for 30 days. Needed: all scores of the window (361 records on the day measured, 4 calls) and the exploited search with no lower score |
| Microsoft | yes, 200 | SUG OData, `latestRevisionDate gt <cursor>` | `_msrc_rows`, `msrc_own_changes`, `msrc_rank` | A partial row from `exploited`, `latestSoftwareRelease` ("Exploitation Detected") and `customerActionRequired` |
| GitHub Advisory Database | yes, 200 | REST, `type=reviewed&sort=updated&modified=>=<cursor>`, 100 a page | `ghsa_rows` | It asks by severity and by publication. It drops the vector, which `way` needs. Withdrawn rows must set `gone` on a `GHSA-…` row |

No endpoint was unreachable. One local trap: the `python3` of this Mac finds no certificate store, so every `urllib` read fails with `CERTIFICATE_VERIFY_FAILED`. `SSL_CERT_FILE=/etc/ssl/cert.pem` in front of the command settles it. The cloud container and the workflow do not have the problem.

**What each new source adds, 30 days.** Say it on the page, so that nobody expects more.

| Source | Adds |
|---|---|
| EUVD | Exploitation of 6 CVEs that neither KEV nor CISA's assessment calls exploited (Ping Identity 2, Trellix 3, Magnolia 1). All 6 have an entry already |
| Microsoft | 4 CVEs called exploited, each in KEV on the same or the next day. 1,409 own CVEs, all in the CVE list |
| GitHub | 83 reviewed advisories without a CVE id, 4 of them critical. No score that the CVE list lacks |

**An advisory of GitHub without a CVE id** gets a row with its `GHSA-…` id, `vendor` left out, `product` as `ecosystem:package`. The lead rule judges it like any row. The entry rule never does, because the list of § 5 names vendors. If its title or identifiers name exactly one CVE id, it is no row of its own and its facts go to that CVE (one of the 4 critical ones, a Microsoft QUIC advisory, is such a case). When a later read gives it a CVE id, the row gets `same_as`, its events stay under the old id, and the CVE's page shows them.

**GitHub: the REST API without a token.** One call reads 100 advisories sorted by change. 30 days were 11 calls, so a read needs one or two. The limit of 60 calls an hour belongs to the address, which a container shares, so a read can still get a 403. That costs nothing: each source has its own cursor, four reads a day try again, and the row stands without GitHub's word meanwhile. After 48 hours without a good read the stream prints a hole. **Rejected:** the git repository (one folder for each advisory, about 300,000 of them to walk, and its records hold vectors but no scores), and OSV's bulk files (`modified_id.csv` is 185 MB, the lists by ecosystem need nine reads and then one request for each advisory, again without scores). **A token would add** 5,000 calls an hour, so no 403 from a shared address. The build works without it. If the operator wants it, that is an `env:` line in the watch workflow and a cloud secret, both a patch for the operator.

**A source that fails** never stops a fire. Limits in seconds: CVE list 240, KEV 90, EPSS 60, EUVD, Microsoft and GitHub 30 each, 480 in all as today. `status: source-unread` stays bound to the CVE list and KEV. The other four give a hole and an old cursor.

**Two tracks become one.** The EUVD window leaves S1's slice. In `tools/plan_sweep.py` go: the `euvd_window` job, `euvd_triaged`, `render_euvd`, `euvd_scope`, `euvd_listed` and the `euvd` block of `probe.json`. The record `enisa-euvd` and `github-advisory` leave the slices of S1 to S4 through a **new** constant `STREAM_SOURCES`. `slice.S8.json` holds both records with their read state, so S8's `source_ledger` answers for them and `state_edit.py ledger` keeps working. S1 keeps `msrc-update-guide`, because a Patch Tuesday is judged as a release, and `euvd-exploited-vendor-watch`, which looks below 9.0. A CVE in `slice.S8.md` is S8's.

## 4. The two rules

**New** module `tools/vuln_known.py` holds the list of § 5 and both rules. Pure functions, no network, no clock. The site prints `LEAD_TEXT` and `ENTRY_TEXT` from the same module, and a test compares each sentence with its clause.

```python
exploited(r)   = bool(r.exploited.by)                       # kev, cisa, euvd, msrc
nine(r)        = r.score is not None and r.score[0] >= 9.0
open_way(r)    = r.way[0] == "N" and r.way[1] == "N"        # network, no login. A user's click may be needed
public(r)      = bool(r.poc)                                # cisa, cna, ref
known(r)       = r.known is not None

entry_rule(r)  = known(r) and (exploited(r) or nine(r))
lead_rule(r)   = not entry_rule(r) and (
                     exploited(r)
                  or public(r) and known(r)                 # see below
                  or nine(r) and open_way(r)
                  or returned(r)                            # vuln_history.news()
                  or own(r))                                # outcome `analyse` of a rule of the profile
```

- **When.** A row is judged when it starts to meet a clause: it does now and did not at the last read. A row that already met it is not raised again. So an edit of the list raises nothing old, and the release admits no backlog.
- **Neither rule waits for CISA's assessment**, and neither asks whether the vendor is known here. `SCORE`, `Known`, `mobile()`, `scored()`, `waiting` and `nameless` leave `tools/vuln_stream.py`.
- **The entry rule wins** when both hold. A dropped CVE that now meets the entry rule is admitted, with its history on the finding.
- **An advisory rule of the profile** (`advisory`, record 0049) stays the third way and is untouched except for the priority (§ 6).
- A row with `gone` meets no rule.

**The word "a public exploit".** D1 leaves the lead rule to the build ("a certain rule should select some for leads"). `brief.md` lists "a public exploit" without a condition. The replay, two windows of 30 days:

| Lead rule | Leads a day | With 30 leads a fire | Leads that have an entry |
|---|---|---|---|
| As worded, with CISA's `poc` | 71 and 66 | 1,224 and 1,066 wait after 30 days, and more each day | 29 of 2,148 and 38 of 1,997 |
| Public exploit only at a known product (recommended) | 22 and 22 | At most 34 and 30 wait, and the queue empties | 29 of 699 and 40 of 680 |

The narrow form gives about 1,400 leads a month less. Among the entries of each window it misses one, a notable one. The exploits in question are mostly VulDB and VulnCheck records of small web applications. Record 0046 rejected the wide form for the same reason ("87 CVEs a day"). The replay counts 89 and 82. A flaw of 9.0 without login and an exploited one stay leads at every vendor.

## 5. The list of well-known products

`config/well-known-products.yaml`, a platform file. Its line for `config/fork-manifest.yaml`, after `config/product-names.yaml`:

```yaml
  - path: "config/well-known-products.yaml"
    class: "platform"
    why: "Products in wide use anywhere, chosen by the platform. It says nothing about what one organization runs: that stands in attack_surface of the profile."
```

**Header of the file**, so that it cannot be read as an estate (record 0030):

```yaml
# Well-known products: where a severe or exploited flaw gets an entry without triage.
#
# This is a list of products in wide use in the world. It is NOT what an organization runs, and nothing
# reads it as that: not the threat model, not the relevance gate, not `attack_surface`. A product that is
# missing here is judged by an agent, it is never excluded.
#
# One line: "<vendor> | <product>, <product>". The vendor is matched in every spelling that
# config/product-names.yaml knows. A product matches when the record's product name, without the vendor's
# name in front, starts with these words. `*` is every product of the vendor. Case, punctuation and legal
# forms do not count. A cloud service the vendor fixes alone does not belong here.
#
# A change moves how many entries a day are published. Replay it first:
#   python3 tools/vuln.py replay --days 30
# The operator edits this list. An instance that wants other products edits it as well.
schema: 1
```

Validation in `vuln.py check` and `tools/test_vuln.py`: keys are unique, each vendor resolves to one id of `product-names.yaml` or stands in a record of the fixtures, no term is a part of another term of the same vendor, no key of the file is named `component`, `version` or `exposure`.

**First list.** 12 families: the eleven of Q2 plus "management", which holds the products KEV names most outside the eleven (web help desks, ERP, service management, server management cards). It was tuned on 2026-11-27 to 12-27 and checked on 2026-10-28 to 11-26 without a change.

```yaml
families:
  - key: "network-edge"
    name: "Network edge"
    products:
      - "Fortinet | fortios, fortiproxy, fortiweb, fortimanager, fortianalyzer, fortiswitchmanager"
      - "Palo Alto Networks | pan os, panorama, cloud ngfw"
      - "Cisco | secure firewall, adaptive security appliance, firepower, ios xe, ios xr, ios, nx os, catalyst sd wan, sd wan, identity services engine"
      - "Check Point | quantum, security gateway, gaia, spark, cloudguard, multiple products"
      - "Citrix | netscaler adc, netscaler gateway, netscaler console, netscaler svm"
      - "F5 | big ip, big iq"
      - "Juniper Networks | junos"
      - "SonicWall | sonicos, sma, sma1000, sma100"
      - "Sophos | firewall, sophos firewall"
      - "WatchGuard | fireware os, firebox"
      - "Barracuda | web application firewall, cloudgen firewall"
      - "Arista Networks | eos, velocloud"
      - "Zyxel | usg, atp, zld"
      - "MikroTik | routeros"
      - "Ubiquiti | unifi os, unifi network"
      - "HPE | aruba, arubaos, central on premises, networking management"
      - "Netgate | pfsense"
      - "OPNsense | core"
      - "HAProxy | haproxy"
  - key: "remote-access"
    name: "Remote access"
    products:
      - "Ivanti | connect secure, policy secure, neurons for zta, endpoint manager mobile, epmm, endpoint manager, epm, sentry, avalanche, virtual traffic manager"
      - "Citrix | virtual apps, workspace app, storefront, xenmobile, endpoint management"
      - "ConnectWise | screenconnect"
      - "BeyondTrust | remote support, privileged remote access"
      - "TeamViewer | full client, host, remote"
      - "AnyDesk | anydesk"
      - "SimpleHelp | simplehelp"
      - "OpenVPN | openvpn"
      - "OpenBSD | openssh"
      - "N-able | n central"
      - "Kaseya | vsa"
      - "Progress | moveit transfer, sharefile storage zones controller"
      - "SolarWinds | serv u"
  - key: "identity"
    name: "Identity and secrets"
    products:
      - "Microsoft | entra connect, active directory"
      - "Okta | access gateway, on prem mfa agent, verify"
      - "Ping Identity | pingfederate, pingaccess, pingam, pingidm, pingid"
      - "Keycloak | *"
      - "Red Hat | build of keycloak, single sign on"
      - "Broadcom | siteminder"
      - "CyberArk | *"
      - "Delinea | secret server"
      - "HashiCorp | vault"
      - "Shibboleth | *"
      - "One Identity | *"
      - "RSA | authentication manager"
      - "Samba | samba"
      - "Fortinet | fortiauthenticator, fortipam"
      - "IBM | security verify access, verify identity access"
  - key: "mail"
    name: "Mail"
    products:
      - "Microsoft | exchange server"
      - "Cisco | secure email"
      - "Synacor | zimbra collaboration"
      - "Zimbra | zimbra collaboration, collaboration"
      - "Roundcube | roundcube, webmail"
      - "Exim | exim"
      - "Postfix | postfix"
      - "Dovecot | *"
      - "Barracuda | email security gateway"
      - "SEPPmail | *"
      - "Proofpoint | *"
      - "SonicWall | email security"
      - "Fortinet | fortimail"
      - "Proxmox | mail gateway"
  - key: "virtualization"
    name: "Virtualization and containers"
    products:
      - "VMware | vcenter, esx, esxi, cloud foundation, nsx, aria, workstation"
      - "Broadcom | vmware vcenter, vmware esx, vmware esxi"
      - "Microsoft | hyper v"
      - "Nutanix | *"
      - "Proxmox | virtual environment, ve"
      - "Citrix | xenserver, hypervisor"
      - "Kubernetes | kubernetes, kubelet, kube apiserver, ingress nginx"
      - "Docker | docker engine, docker desktop, engine, desktop, moby"
      - "SUSE | rancher"
      - "Oracle | vm virtualbox"
  - key: "operating-systems"
    name: "Operating systems"
    products:
      - "Microsoft | windows 10, windows 11, windows server"
      - "Canonical | ubuntu"
      - "Debian | debian linux"
      - "SUSE | linux enterprise"
      - "Apple | macos, ios and ipados, ios, ipados"
      - "OpenSSL | openssl"
  - key: "browsers"
    name: "Browsers"
    products:
      - "Google | chrome"
      - "Mozilla | firefox, firefox esr"
      - "Microsoft | edge"
      - "Apple | safari"
  - key: "office"
    name: "Office and collaboration"
    products:
      - "Microsoft | 365 apps, office 2016, office 2019, office ltsc, outlook, word, excel, sharepoint"
      - "Adobe | acrobat, acrobat reader"
      - "Atlassian | confluence, jira"
      - "Mitel | micollab, mivoice"
      - "Cisco | unified communications manager, webex"
      - "Nextcloud | nextcloud server, server"
      - "PaperCut | papercut ng mf, ng mf, papercut ng, papercut mf"
      - "Mattermost | mattermost"
      - "Citrix | sharefile"
      - "LibreOffice | libreoffice"
  - key: "backup"
    name: "Backup and storage"
    products:
      - "Veeam | backup and replication, backup enterprise manager, one, service provider console"
      - "Commvault | *"
      - "Veritas | netbackup, backup exec"
      - "Cohesity | *"
      - "Rubrik | *"
      - "Acronis | cyber protect, cyber backup, backup"
      - "NetApp | ontap, snapcenter"
      - "Synology | diskstation manager"
      - "QNAP | qts, quts hero"
      - "Dell | powerprotect, idrac, unity, powerscale onefs"
  - key: "databases"
    name: "Databases"
    products:
      - "Oracle | database server, mysql server"
      - "Microsoft | sql server"
      - "PostgreSQL | postgresql"
      - "MariaDB | *"
      - "MongoDB | mongodb server, ops manager"
      - "Redis | redis"
      - "Elastic | elasticsearch, kibana"
      - "SAP | hana"
      - "IBM | db2"
  - key: "developer-platforms"
    name: "Developer platforms and web servers"
    products:
      - "GitLab | gitlab"
      - "GitHub | enterprise server"
      - "Atlassian | bitbucket, bamboo, crowd"
      - "JetBrains | teamcity"
      - "Jenkins Project | jenkins"
      - "Jenkins | jenkins"
      - "Sonatype | nexus repository"
      - "JFrog | artifactory"
      - "Gitea | gitea"
      - "Argoproj | argo cd"
      - "Apache | tomcat, http server, struts, activemq"
      - "F5 | nginx plus, nginx open source"
      - "PHP Group | php"
      - "Microsoft | .net framework, net framework, internet information services, visual studio 2022"
      - "Drupal | drupal core"
      - "TYPO3 | typo3 cms"
      - "WordPress | wordpress"
      - "Grafana | grafana, grafana oss, grafana enterprise"
      - "Oracle | weblogic server"
  - key: "management"
    name: "Management, monitoring and business platforms"
    products:
      - "SolarWinds | web help desk, platform, orion"
      - "ManageEngine | *"
      - "Zohocorp | *"
      - "SAP | netweaver, web dispatcher, s 4hana, commerce cloud"
      - "Oracle | e business suite, peoplesoft enterprise peopletools, identity manager"
      - "ServiceNow | *"
      - "Splunk | splunk enterprise"
      - "Trend Micro | apex one, apex central"
      - "Trellix | *"
      - "Ivanti | it service management, neurons for itsm"
      - "Zabbix | zabbix"
      - "Microsoft | configuration manager, system center, defender"
      - "Adobe | commerce, magento, coldfusion, experience manager"
      - "HPE | integrated lights out, oneview"
```

**Left out on purpose**, each because it brought entries nobody would act on by itself: the upstream Linux kernel (104 CVEs of 9.0 and up in 30 days, and the fix reaches readers through a distribution), Red Hat Enterprise Linux and OpenShift (a record for each package), Android (9 such CVEs in 30 days, all in one bulletin), Xen, SpamAssassin, the Teams SDK. When one of them is exploited it is a lead like any other.

**On the site:** a closed block "Which products get an entry without triage" on `/vulnerabilities/`, one line a family, headed by the first two sentences of the header above.

## 6. Who does what in a fire

| Step | Who | What |
|---|---|---|
| Phase 0 | `vuln.py stream` | Reads the sources, writes `cve-stream.json`, `slice.S8.md` and `slice.S8.json`. Writes no store file, as today |
| Phase 1 | `cti-research`, domain `S8: Vulnerability stream` | Researches the due findings and the leads of its slice. A second spawn `S9` when there are more than 20 rows in all |
| Phase 2 | main agent | Judges leads by PD-11. Due findings never enter `triage.json` |
| Phase 4 | main agent | Composes each due finding as `prompts/rule-admitted.md` says (**new**) and sets the priority |
| Phase 5 | `vuln.py stream-close` | Settles each lead and each due finding, writes rows, state and history |

**The names `S8` and `S9`** fit the patterns that exist (`findings_close.py:52`, `:213`, `check_run.py:7366`). `findings_close._slices` reads `slice.S8.json` without a change, and the brief of `S9` names `slice.S8.md`. `plan_sweep.DOMAINS` stays S1 to S4. S1 loses the leads and the EUVD window. S6 and S7 stay for the profile's own advisories.

**`slice.S8.md`**, written by `vuln_stream.write_slice()` (**new**), at most 40 KB: first the due findings, then the leads, each with ids, vendor, product, score with whose and version, `way`, exploitation with who and since, EPSS, `ref`, `covered_by`, and the history of a returned one. At the end the read state of the six sources and the holes.

### A due finding

```json
{"id": "due-1a2b3c4d", "rule": "score", "family": "network-edge", "vendor": "Fortinet", "product": "fortios",
 "cves": ["CVE-…"], "facts": {"CVE-…": {"score": [9.8, "3.1", "cna"], "way": "NNN", "exploited": null, "poc": [], "epss": 0.02}},
 "refs": ["https://…"], "covered_by": [], "history": [], "first_day": "2026-12-28", "carried": 0,
 "wait": null, "disposition": null}
```

`id` is `due-` and the first 8 hex digits of the SHA-256 of the lowest CVE id. `rule` is `exploited` when any CVE of it is, else `score`.

**One finding, one entry.** Rows of one read are one due finding when they share vendor and matched product, or when they share `ref` and that URL names no single CVE. The agent may go further: several due findings of one vendor release are one entry, and the block then holds several ids. It never writes two entries for one flaw.

**Covered already.**

| Case | What happens |
|---|---|
| All CVEs in `cves[]` of entries, rule `score` | Never due. The status is `entry` |
| All CVEs in `cves[]`, rule `exploited` | Due with `covered_by`. An `update` when the entry does not say it, else `covered` |
| An entry covers the flaw but lacks a CVE | An `update` that adds it, `internal: true` when a reader learns nothing |
| No entry | A new entry |

**Dispositions.** `entry:<id>` and `update:<id>` are set by `stream-close` from the block. The agent sets the other three with `vuln.py due <run-id> <due-id> <word> "<note>"`:

- `covered`: an entry says it all. Refused unless every CVE stands in `cves[]` of an entry.
- `wait`: no page can be cited. It returns in the next fire, after the fresh ones. The note says what was tried.
- `mismatch`: the record is not about the listed product (the Teams SDK matched Teams). The finding becomes a lead of the same fire, judged like any other, and the audit corrects the list. This is a fact about the product, never about relevance. The note names the product.

No word for "not relevant" exists.

**The block**, on a new entry or added by the changelog record that covers it (`fields: [rule_admission]`):

```yaml
rule_admission:
  ids: ["due-1a2b3c4d"]
  rule: "score"            # or "exploited"
  family: "network-edge"
  computed_at: "2026-12-28T03:57Z"
```

It is apart from `rule_advisory`, because that one needs a configured component, and forks and their entries hold it. An entry may carry both. Validation: `content_model.rule_admission_problems` (**new**).

**The gate.** `check_rule_admissions` (**new**), FAIL: an id in the block that this fire added and that its `cve-stream.json` does not hold. WARN: one of the due findings this fire was given has no disposition. This is what ensures an entry (D1: "There should be a certain way on how to ensure").

**Sources and length.** The two-source rule and its carve-outs apply. When only the vendor's page exists: two or three sentences and `verification: single-source`, as for a computed advisory. No page, no entry, but `wait`.

**A scope exclusion of the profile** is a rule of the organization, not a triage. A due finding that `scope_rules.match` excludes in full gets the disposition `scope` from the tool, never when it is exploited (record 0054). The history gets `dropped` with the reason `scope`. The public profile has none.

**Bound.** At most 8 due findings a fire, exploited first, then the oldest. The rest is carried and printed. Replay with one fire a day, window 1 and window 2: with 8, at most 9 and 7 wait, on 5 and 3 days, and both windows end at 0. With 4, 16 and 13 wait. More fires a day only shorten it. **Leads: 30 a fire** (`CAP`, today 15). Then at most 34 and 30 wait and the queue empties. With 15, 233 wait after 30 days. A due finding carried for the third time, or waiting for 14 days, is named in the run record's `Coverage gaps:`. The bounds limit a fire, not the count of entries (record 0017).

### The tool sets no entry priority any more

Every place that does it today:

| Place | Change |
|---|---|
| `tools/vuln_rules.py:205` `priority()`, `:201` its use, `:249` the sort | Delete. `placed()` sorts exploited first, then by highest score |
| `tools/vuln.py:568` key check, `:632` print | Drop the key. An old file that still has it is read |
| `site/cve_stream.py:232` default, `site/data_keys.json` `cve-stream:advisories[]` | Drop the key |
| `tools/test_vuln.py:458`, `:1125`, `:2072` | Test that no advisory and no due finding has the key |
| `prompts/computed-advisory.md` lines 5 and 24 | § 9 |
| `.claude/agents/cti-verification.md:97`, `prompts/verification.md:24` | § 9 |
| `docs/vulnerability-layer.md:243`, `docs/pipeline.md` § Rule advisory | § 9 |

`vuln_engine.priority()` stays: it computes the urgency class of an installed component (`act`, `attend`), not an entry's priority. A test holds that no value of it reaches an entry field.

## 7. Commands

| `tools/vuln.py` | After the change | Reads | Writes |
|---|---|---|---|
| `stream <run-id>` | Changed: six sources, two rules, due findings, slice | sources, `state/cves/`, state, history, entries, profile, product list | `work/<run-id>/cve-stream.json`, `cve-rows.jsonl` (rows to write), `slice.S8.md`, `slice.S8.json` |
| `due <run-id> <due-id> covered\|wait\|mismatch "<note>"` | **New** | `cve-stream.json`, entries | `cve-stream.json` |
| `stream-drop <run-id> <lead-id> <reason> "<note>"` | Same. Refuses a due finding | | `cve-stream.json` |
| `stream-close <run-id>` | Changed: also settles due findings and writes rows | `cve-stream.json`, `cve-rows.jsonl`, entries | `state/cves/`, `cve_stream.json`, `cve_history.jsonl` |
| `watch` | Changed: same read, rows and carried leads and due findings. Composes nothing | as `stream` | as `stream-close` |
| `watch --paths` | Changed: prints `state/cves` once it exists | | |
| `status <CVE\|GHSA>` | **New**: row, status, rule, whose score, history | rows, history, entries | |
| `seed --days 30` | **New**, run once at release: rows without leads, due findings or events. Refuses when rows exist, `--resume` fills gaps | sources | `state/cves/`, cursors |
| `replay --days N [--list <file>]` | **New**: § 10 | sources, entries | nothing in the store |
| `check` | Also the product list, rows (sorted, unique, right file, no unknown key) | | |
| `stream --review --since` | Also due findings and their dispositions, by family | | |
| `history`, `name`, `update`, `show`, `explain`, `readback`, `advisories`, `advisory-wait` | Same | | |

`cve-rows.jsonl` stays under `work/<run-id>/` and is gitignored: its content reaches `state/cves/` in the same commit, and the watch would double it otherwise.

**The workflow `cve-watch.yml` does not change.** It calls `watch` and stages what `watch --paths` prints. `--paths` runs after `watch`, so the new directory exists by then. The three new sources need 30 seconds each at most, inside the 30 minutes of the job. The first watch on the new tree must follow the seed, so the seed is part of the release commit.

## 8. The site

| | |
|---|---|
| Address | `/vulnerabilities/`, one page, one menu item "Vulnerabilities" |
| Opens on | What was decided in the last 7 days (entry, lead, dropped), exploited first, then newest. "All tracked" is one tap away |
| Redirects | `/cves/` and `/stream/` through `render_redirect_page`, query and fragment kept. `/cves/<id>/` stays the address of a CVE page, so no link of an export breaks |
| Pages | A CVE with an entry, a lead event or a decision, now or ever. No other (Q1). An address without a page: the 404 page offers `/vulnerabilities/?q=<id>` |

**Filters**, all in the address: `status` (entry, lead, dropped, tracked), `exploited` (any, `kev`, `cisa`, `euvd`, `msrc`, public exploit), `score` (9 and up, 7 and up, any, none), `days` (1, 7, 30, 90), `family`, `q` (id, vendor, product, title). Each row prints score, whose and version, the rule that chose it, and its sources.

**Data files**, all under `/data/vulns/`:

| File | Holds | Size |
|---|---|---|
| `index.json` | Schema, build time, source states with the last read, holes, both rule texts, product families, counts by day and status, list of parts | under 60 KB |
| `decided.json` | Every row of 90 days whose status is not `tracked`, and older ones that are exploited | under 1 MB |
| `day/<YYYY-MM-DD>.json` | All rows of one day of publication, 90 days | 0.2 MB, 1 MB at most |
| `older.json` | Rows of `state/cves/older/` that changed in 90 days | under 1 MB |

The page loads `index.json` and `decided.json`. It loads day files only when the reader picks `tracked` or searches: 7 days are about 1.5 MB (0.2 MB compressed). A search for a full CVE id outside 90 days answers with the link to its CVE page or to cve.org. Each part has its own stop of 4 MiB, which replaces the 16 MiB of `site/cve_stream.py:39`. Every new key needs its line in `site/data_keys.json`, or the build fails.

`/data/cve-stream.json` keeps its address and its keys for one release with `deprecated: true` and `page: /vulnerabilities/`, because forks and exports may read it. `llms.txt` names the new files.

Without JavaScript the page shows the decided rows of 7 days as HTML, at most 100. Wave 4 owns layout and look. This section fixes data, addresses and filters only.

**Not an entry.** Rows are marked "from public records, not reviewed", as the stream is today. The landing page, feeds and briefs take nothing from the rows.

## 9. Records and texts

### Records

Numbers follow the order of creation, the newest today is 0064. Reasons are D1 and Q1 of 2026-12-27, quoted from `decisions.md`, plus the numbers of § 10. No reason is added.

| New record | Status change | Carries |
|---|---|---|
| "Every CVE is a row, and a rule chooses the leads" | `--supersedes 0046` | D1: "There should be a stream of vulnerabilities with all possible CVE numbers. Then a certain rule should select some for leads for vulnerability research agent, that should check them out." The page and prose limit of Q1. Rejected: a lead for every public exploit (71 a day), a stored status, leads only at known vendors (0046). Reopen: fewer than one lead in 20 becomes an entry over four weeks, the queue does not empty for a week, the audit finds a critical flaw without a lead |
| "A rule admits a severe flaw in a well-known product, and the agent sets the priority" | `--supersedes 0049` | D1: "Another rule should select some that lead to entries without triage by an agent. The agent only renders the entry and decides priority and similar." Restates what stays of 0049: the profile's own rule, the wait, the ten a fire. Rejected: a priority set by the tool (0049 had it), no list (every flaw of 9.0 is 58 CVEs a day), the profile's estate as the list (0030). Reopen: above three entries a day over 30 days, more than one `mismatch` in 20, waits in more than one of five |
| "Six public sources feed one row, GitHub without a token" | none, links 0051 and 0052 | D1: "Ensure that also ENISA and Microsoft and GitHub pages all relevant information flows into this stream and is parsed." What each adds (§ 3), Q9, Q11. Rejected: OSV bulk, the git repository of advisories, a token. Reopen: GitHub unread for a week |
| "The rows are files by day of publication" | none, links 0050 | Split, sizes, merge. Rejected: months, ranges of ids, one file, a database file. Reopen: `state/cves/` passes 200 MB |

**Stay as they are:** 0017 (no count, the bounds are of a fire), 0027 (critical bar), 0028, 0030 (the list is no attack surface), 0044 (computed layer for the estate), 0045, 0048, 0050, 0051, 0052, 0054, 0055. `adr.py` can only supersede a whole record. That is why 0049's successor restates its valid half.

Both superseded records are named in `CLAUDE.md`, `docs/` and the prompts. The docs set greps for `0046` and `0049` and points to the successors, never inside `docs/adr/` or `docs/audits/`.

### Sentences

Exact replacements. `<R1>` and `<R2>` are the numbers of the first two new records.

**`prompts/architecture-challenge.md` line 38**, last sentence, old: "The platform does not become a copy of a CVE database." New: "A CVE without an entry, a lead or a decision has a row of facts and nothing else: no page and no prose."

**`CLAUDE.md`** (the commander edits it):

- § Hard rules, "NEVER inflate volume". Old: "The one path beside the gate is an advisory that the organization's own rule made over its own configured products ([0049](…)): it is verified like every entry, and the empty public profile makes none." New: "Two paths stand beside the gate ([<R2>](…)). A flaw of 9.0 and up, or an exploited one, in a product of `config/well-known-products.yaml` gets an entry without triage. So does an advisory that the organization's own rule made over its configured products. The agent composes both, sets the priority by the same bars, and both are verified like every entry."
- § What this repo is. Old: "Beside the entries, `tools/vuln.py` gives each fire a CVE stream of leads from public records, judged like any candidate, and computes which CVEs concern the configured products. That layer is separate, unreviewed and marked so. An advisory that a rule of the profile made is researched and composed, never triaged (`prompts/computed-advisory.md`)." New: "Beside the entries, `tools/vuln.py` keeps a row for every CVE from six public sources (`state/cves/`). One rule picks leads, judged like any candidate. A second rule picks findings that get an entry without triage (`prompts/rule-admitted.md`). It also computes which CVEs concern the configured products, and an advisory that a rule of the profile made is composed, never triaged (`prompts/computed-advisory.md`). The rows are unreviewed and marked so."
- § Key commands, row "CVE leads for a fire": the text becomes "Vulnerability stream: rows, leads and due findings of a fire, and which CVEs concern the configured products", and the command list gains `due <run-id> <due-id> covered\|wait\|mismatch "<note>"`, `status <CVE>` and `replay --days N`.
- § Branching: the conflict list gains "the files under `state/cves/`".

**`prompts/cti-run.md`**

- Line 104. New: "**Two exceptions to the gate.** A due finding of the vulnerability stream is admitted by the platform's rule (`prompts/rule-admitted.md`), and an advisory that a rule of the profile computed over the organization's own products by that rule (`prompts/computed-advisory.md`). Both are composed, never triaged. Nothing else enters without the gate."
- Line 216. New: "`state/cves/` # one row for every CVE (tools/vuln.py)", and `state/cve_stream.json` reads "leads and due findings, what became of them".
- Line 317, heading: "**Then the vulnerability stream**, six public sources, one row for every CVE, and two rules over the rows (give the call `timeout: 600000`):". After the command: "It writes `work/<run-id>/cve-stream.json` and S8's slice, and prints two lists. **Due findings** (`due-…`) met the entry rule: a well-known product with a score of 9.0 and up, or with exploitation. Each gets an entry, or a named reason why it cannot have one yet. **Leads** (`L01`) are records to research, never findings." The sentences from "One marked `covered:<entry-id>`" on stay.
- Item 6, line 367: "the CVE stream's open lead ids and `work/<run-id>/cve-stream.json` (S1), the leads among them that carry a `history` (why each came back)," goes. S8's brief needs only its slice.
- Line 373, S1 row: "CVE stream leads, ENISA EUVD," goes. S1's completeness duty keeps scheduled releases and adds: "A CVE that stands in `slice.S8.md` is S8's. Name it only when your source says more than its row."
- New section before line 403, "### S8: the vulnerability stream": "Only when `work/<run-id>/slice.S8.md` exists and holds a row. One `cti-research` agent with `Domain: S8, vulnerability stream` and the path of the slice. With more than 20 rows a second one (`S9`): S8 takes the due findings and the first leads, S9 the rest, and each brief names its ids. It runs beside S1 to S4."
- Line 447, first sentence: "**Leads of the vulnerability stream** are judged like any candidate:". The rest stays. Line 455 becomes: "**Due findings and computed advisories are no candidates.** They stay out of `triage.json`, and items 7 to 9 are not applied to them. When a candidate is about the same flaw, both are one entry, and it carries the block. No step here drops one."
- Line 708, after the first sentence: "It also settles each due finding from the `rule_admission` block of the entry that covers it, and writes the rows. Exit 1 names each one that is open: compose it, or record `python3 tools/vuln.py due "$RUN_ID" due-1a2b3c4d covered|wait|mismatch "<note>"`."

**`prompts/rule-admitted.md`** (new, under 60 lines, built like `computed-advisory.md`):

1. "The platform's rule has decided that each due finding in `work/<run-id>/cve-stream.json` gets an entry. You compose it, you do not triage it. Never judge its relevance or leave it out. Everything else in Phase 4 applies."
2. Where it goes: the table "Covered already" of § 6. One entry for one release of a vendor.
3. The block, as in § 6.
4. "**You set the priority**, by the same bars as for every entry. The rule says that an entry exists, never how urgent it is. `routine` is a valid answer, `critical` needs the critical bar. A score alone raises nothing."
5. "Below `high` two or three sentences are enough: what an attacker gains, what the attack needs, the fixed version."
6. "Whose score it is stands in the row. When the vendor's page gives another one, write the vendor's and cite it."
7. The three words `covered`, `wait`, `mismatch`, each with its condition.

**`prompts/computed-advisory.md`**. Line 5: "or change the rule, the computed answer or the priority" becomes "or change the rule or the computed answer". Item 3: "**You set the priority**, by the same bars as for every entry. That the product is configured and installed counts as exposure. An update never lowers the entry's priority."

**`.claude/agents/cti-research.md`** line 71 moves under a heading "S8 and S9: the vulnerability stream", "(S1, when your brief names them)" becomes "(S8 and S9)", and it opens with: "**Due findings first.** The rule has decided that each one gets an entry. You do not judge whether it matters. Return one item for each, its title starting with the id: the vendor's advisory, what an attack needs, the fixed version, a word on exploitation, a public exploit, and what you looked for and did not find. When the record is about another product than the family says, say so with the product's name. When no page can be cited, use the form of S6." `findings_close.unsourced_advisories` accepts that form for `S8` and `S9` with `due-` ids.

**`.claude/agents/cti-verification.md`** line 97 and **`prompts/verification.md`** line 24: "The entry's relevance (F7), the priority the row sets (F16) and a missing second source are no findings on it" becomes "The entry's relevance (F7) and a missing second source are no findings on it. Its priority is judged like any other (F16)". A new sentence before it: "The same holds for a `rule_admission` block and the `due[]` list of `work/<run-id>/cve-stream.json`: an id this fire added without a row there is F4. That row is no source for a claim. The score, the affected and the fixed version need their citation."

**`prompts/quality-audit.md`** item 19: "CVE stream" becomes "Vulnerability stream". New after "the holes it names": "Then the due findings: how many a day, how many became a new entry, their priorities, and each `mismatch` and `wait` with its note. A `mismatch` is fixed in `config/well-known-products.yaml` after `vuln.py replay` with the changed list. Above three findings a day over 30 days, write one recommendation to the operator with the numbers by family."

**`prompts/check-run-fixes.md`**: rows `rule-admissions` (FAIL, WARN) after line 60, and line 101 gains "Without due findings no entry gets a `rule_admission` block."

**`docs/pipeline.md`**: § Rule advisory loses "`priority` comes from the tool". New § Rule admission with the block and the gate, and a § Vulnerability rows with the table of § 1 and the status table. It is the normative text. `docs/vulnerability-layer.md` explains it.

## 10. The replay

**This is the number the operator asked for (Q3).** Entry rule, list of § 5, 30 days each.

| | 2026-11-27 to 12-27, the list was tuned here | 2026-10-28 to 11-26, checked without a change |
|---|---|---|
| CVEs that met the rule | 400 | 318 |
| **Findings (one entry each) a day** | **2.90** (87) | **3.00** (90) |
| **Of these, no entry holds one today, a day** | **1.43** (43) | **1.50** (45) |
| Largest day | 17, Patch Tuesday | 15, Patch Tuesday |
| With exploitation, of these without an entry | 23, 6 | 13, 0 |
| Priority of those that have an entry | 10 critical, 23 high, 9 notable | 2 critical, 26 high, 12 notable |
| With the untuned list: findings, new | 3.53, 2.03 | 3.33, 1.77 |

By family, findings and of these without an entry:

| Family | Window 1 | Window 2 |
|---|---|---|
| network-edge | 12, 2 | 12, 2 |
| remote-access | 3, 1 | 7, 1 |
| identity | 7, 0 | 4, 2 |
| mail | 5, 1 | 4, 0 |
| virtualization | 2, 2 | 6, 2 |
| operating-systems | 8, 5 | 6, 4 |
| browsers | 7, 7 | 17, 15 |
| office | 5, 3 | 5, 3 |
| backup | 4, 2 | 3, 1 |
| databases | 4, 1 | 3, 1 |
| developer-platforms | 18, 10 | 8, 4 |
| management | 12, 9 | 15, 10 |

**Reading.** The rule at 2.9 to 3.0 a day stands at the limit, not above it. About half of it is work the platform does already, and 1.4 to 1.5 entries a day are new. With the measured cost of 3.40 to 4.60 USD for an entry that is about 5 to 7 USD a day for the new ones. The updates on held entries cost extra, unmeasured. The new ones are mostly not exploited.

**The lever, if three is too much:** browsers. 22 of their 24 findings had no entry, because a browser updates itself and no agent found them worth one. As leads only, the rule gives 2.67 and 2.43 findings a day, and 1.20 and 1.00 new ones. The operator named browsers in Q2, so that is their choice.

**Limits.** (1) Findings are grouped by product and day or by advisory. An agent joins more (one release, one entry), so the real count is a little lower. (2) "Has an entry" is read from `cves[]` of today's store. An entry that covers a flaw without its CVE counts as new. (3) Records are read once a day at the state of that day, a score that came and went inside a day is not seen. (4) EUVD's and Microsoft's marks were tested apart. They add no finding without an entry. (5) Two windows of 30 days, both with one Patch Tuesday. (6) KEV added 10 old CVEs on one day (12-16). Such a batch passes the limit of 8 a fire and is carried.

**Lead rule**, same windows: 22.4 and 21.5 leads a day, median 23 and 19, largest day 47 and 49 (as worded: 70.7 and 65.5, 152 and 140).

**What the rules miss.** Of 73 and 78 entries of the windows with a CVE, 16 and 27 met neither rule, 5 and 8 of them critical or high, none critical. They came from the news, vendor bulletins and new facts on old CVEs. So S1 to S4 stay necessary, and no text may say that the stream finds everything.

**`vuln.py replay --days N [--end DATE] [--list FILE]`**, the outline of the scripts used here:

1. `CveList.refresh()`, then for each day `state_of(day)` and `git diff-tree` between two days: the CVEs that changed, with the old and new blob.
2. `records()` for both blobs (30 days: 77,000 records, 130 to 150 MB in the cache of `state/cache`, which is ignored, 10 to 20 minutes the first time).
3. KEV by `dateAdded`. EPSS is not needed.
4. Build the row before and after with `vuln_rows.build`, ask `vuln_known.entry_rule` and `lead_rule` of both. A CVE counts on the day the answer turns true.
5. Group as `stream` does, with the same function.
6. Print findings a day, by family, held by `entries/` or not, the largest day, and the carry for the bound.

It calls the functions of the stream, never copies them. **Before the rule goes live the commander runs it on the built code.** The result must be within 10 percent of this table. If it is above three a day, the rule waits for the operator, and the rows, leads and the page ship without it: `ENTRY_RULE_ON = False` in `tools/vuln_known.py` turns each such row into a lead.

On this Mac put `SSL_CERT_FILE=/etc/ssl/cert.pem` in front.

## 11. The build plan

### Fix sets, no file in two sets

| Set | Files | Builds |
|---|---|---|
| **A core** | `tools/vuln_rows.py` (new), `tools/vuln_stream.py`, `tools/vuln_history.py`, `tools/vuln_engine.py`, `tools/vuln.py`, `tools/test_vuln.py`, `tools/test_vuln_rows.py` (new), `.gitignore` | Row, status, files, `stream`, `due`, `status`, `seed`, `replay`, `stream-close`, slice |
| **B sources** | `tools/vuln_feeds.py` (new), `tools/vuln_sources.py`, `tools/fetch_source.py`, `tools/test_vuln_feeds.py` (new), fixtures | Three adapters, `poc` in `trim()` |
| **C rules** | `tools/vuln_known.py` (new), `config/well-known-products.yaml` (new), `config/fork-manifest.yaml`, `tools/vuln_rules.py`, `tools/test_vuln_known.py` (new) | Two rules, the list, priority out of the profile's advisories |
| **D pipeline** | `tools/merge_state.py`, `publish_run.py`, `plan_sweep.py`, `check_run.py`, `findings_close.py`, `run_record.py`, `coverage_lookup.py`, `site/content_model.py`, and the test of each | Merge, staging, S1 without EUVD, gate, block |
| **E prompts** | `prompts/*.md` except `CHANGELOG.md`, `.claude/agents/*.md` | § 9, word for word. Then `test_prompt_commands.py` and `compose_prompts.py --check` |
| **F site** | `site/cve_stream.py`, `site/cve_history.py`, `site/build.py`, `site/data_keys.json`, `site/test_cve_pages.py`, `site/test_build.py`, `site/browser_check.js` | § 8 |
| **G docs** | `docs/adr/`, `docs/pipeline.md`, `docs/vulnerability-layer.md`, `docs/architecture.md`, `docs/operating.md`, `docs/private-deployment.md`, `docs/operator-patches.md`, `README.md`, `site/README.md` | § 9 |

The commander owns `CLAUDE.md`, the banners, `prompts/CHANGELOG.md`, `.claude/memory/`, the seed and the commit. `tools/fork_sync.py` needs a test only, in set D.

### Interfaces between the sets

```python
# vuln_rows.py (A)
build(rec, marks, today, known) -> dict          # one row from trim() and the marks of all sources
path_of(row) -> str                              # "2026/2026-12-28.jsonl" or "older/2024-03.jsonl"
load(root, since=None) -> (dict[id, row], list[str])      # rows and problems, never raises
write(root, rows) -> list[str]                   # paths written, only files whose bytes change
status(row, events, held, open_ids) -> (str, str | None)  # status and rule
group(rows, history) -> list[dict]               # due findings
# vuln_feeds.py (B): each -> {id: marks}, raises vs.SourceError
euvd(cursor, now), msrc(cursor, now), github(cursor, now)
# marks: {"exploited": [who], "since": day, "poc": [who], "score": [n, version, by], "way": "NNN",
#         "ref": url, "title": text, "vendor": text, "product": text, "pub": day, "mod": day, "gone": day, "src": who}
# vuln_known.py (C)
load_list(path) -> Known
Known.match(vendor, product) -> (family, term) | None
exploited(row), nine(row), open_way(row), public(row), known(row)
entry_rule(row) -> str | None                    # "score" | "exploited"
lead_rule(row, returned=False, own=False) -> str | None
ENTRY_RULE_ON, LEAD_TEXT, ENTRY_TEXT
# content_model.py (D)
RULE_ADMISSION_KEYS, rule_admission_problems(fm) -> list[str]
```

### Order

1. **C and B** first, in parallel. They need only this file.
2. **A**, against C's and B's functions, and **D**, in parallel.
3. **E, F and G** in parallel. F builds against a fixture of rows written with `vuln_rows.write`.
4. The commander: full tests, `replay` on the built code, `seed --days 30`, `check`, the build of the site, a trial fire's `stream` and `stream-close` in a copy of the tree, then banner, changelog, commit.

The seed runs last and in the release commit, so that no watch run writes rows from an older tree. About 7 MB in 60 files.

**A fire that runs during the release:** its container has the old code and writes `cve_stream.json` version 1. The merge takes the side with version 2 and adds the other side's leads and reads. That needs a test in set D.

### Tests

Fast unit tests carry the rules, one contract test for each interface, one end-to-end run on fixtures. No test uses the network.

| Set | Must be proved |
|---|---|
| A | **Score:** 4.0 before 3.1 for one publisher, publisher before CISA, CISA before EUVD, `by` and `version` set, 2.0 without a prefix. **Status:** table with each line of § 1 and the order between them. **Rows:** same input twice writes no byte, a change of `mod` alone writes nothing, an old CVE goes to `older/`, a damaged line costs one row and a message. **Edge:** a row that already met a rule is not raised again, an edited list raises nothing. **End to end:** fixtures, `stream`, a fake entry with the block, `stream-close`, then `watch`: no finding lost or doubled. **Due:** 20 findings give 8 now and 12 carried, exploited first. `covered` is refused while a CVE is missing. A returned drop meets the entry rule with its history. No output has the key `priority` |
| B | A recorded answer of each source gives the marks above. HTTP 403, a cut file, an empty page and a changed shape raise `SourceError`, and the stream goes on with the old cursor. A second page is read. A withdrawn advisory sets `gone`. An advisory without a CVE keeps its `GHSA` id, one that names a CVE in its title does not. Hostile text (control characters, 10 KB, markup) is cut by `safe` |
| C | Truth table of both rules over exploited × score 8.9, 9.0, none × `way` × known. User interaction changes nothing. `Fortinet, Inc.` equals `Fortinet`. "Teams SDK" and "Exchange Online" do not match. A product of the list never counts as configured in `vuln.py update`, the threat model or the relevance gate. Rule text and clause agree |
| D | Merge of rows in both directions gives the same bytes, both sides' marks survive, `threat-model/` paths work as before. Version 1 against version 2 of the stream file. `publish_run` stages a new day file. `fork_sync init` removes every row. S1's slice has no EUVD and S1's ledger passes. Gate: unknown id FAILs, open due finding WARNs, `rule_advisory` entries of the store pass unchanged |
| E | `test_prompt_commands.py` finds every new command. No prompt says that the tool sets a priority (grep) |
| F | Both old addresses redirect. A tracked CVE has no page, a dropped one has. Every part is under 4 MiB. A damaged row file builds with a message. Filters work from the address in `browser_check.js`. A row names whose score it is |
| G | `adr.py check`. No link to a superseded record outside `docs/adr/` and `docs/audits/` |

**Gaps in today's tests** that this wave touches: no test covers the choice between CVSS versions, and none covers a merge while the state's version changes.

## 12. For the commander

| # | Question | Recommendation |
|---|---|---|
| 1 | Does "a public exploit" make a lead at every product? | No, only at a known product (§ 4). As worded the queue never empties |
| 2 | Which count stands against the operator's three a day? | Bring both: 2.9 to 3.0 findings, 1.4 to 1.5 of them new. The second window is exactly 3.00, so the average is not above the limit but the margin is zero. Send the operator the table of § 10 and the browser lever before the rule goes live |
| 3 | May the agent say that a record is not about the listed product (`mismatch`)? | Yes. It is a fact, it turns into a lead, and the audit fixes the list. Without it a wrong match forces a wrong entry |
| 4 | The names left out of the list (§ 5: Linux kernel, RHEL and OpenShift, Xen, Android, SpamAssassin, Teams) | Accept, and show the operator the list with them named. With them the rule gives 3.53 and 3.33 a day |
| 5 | A twelfth family, "management" | Accept. 12 and 15 findings a window, and KEV names these products often |
| 6 | Bounds of 8 due findings and 30 leads a fire | Accept as guides, look again after two weeks |
| 7 | Seed of 30 days, about 7 MB in one commit | Accept. Without it the page starts empty |
| 8 | GitHub without a token | Accept. A token is an operator patch, listed as optional |
