# Lane E: the vulnerability layer

**Verdict: holds with changes.** The engine picks the right product name and says "cannot tell" when a record is thin. It still shows a wrong fix on public pages, a false "affected" for 40% of its BIG-IP rows, and an update target below a fix that the store itself names.

"Measured" means a count or a command result. "Judged" means my reading.

## 1. Standards measured against

| Standard | Source text | Read |
|---|---|---|
| CVE JSON 5.x | https://raw.githubusercontent.com/CVEProject/cve-schema/main/schema/CVE_Record_Format.json | relevant fields |
| CSAF 2.0 and VEX profile | https://docs.oasis-open.org/csaf/csaf/v2.0/os/csaf-v2.0-os.html and its JSON schema | relevant sections |
| CISA minimum requirements for VEX | https://www.cisa.gov/sites/default/files/2023-04/minimum-requirements-for-vex-508c.pdf | yes |
| VEX status justifications | https://www.cisa.gov/sites/default/files/publications/VEX_Status_Justification_Jun22.pdf | yes |
| OSV schema | https://ossf.github.io/osv-schema/ | the `affected` part only |
| CPE 2.3 (NISTIR 7695), purl | NIST report, https://www.packageurl.org/docs/purl/introduction | fetched, not read closely |

No finding below rests on the CPE or purl text alone. The CPE pattern I test against is the one inside the CSAF schema.

What the texts say that matters here:

- CVE: a version that no range names takes `defaultStatus`, and that is `unknown` when it is absent. `solutions`, `workarounds` and `configurations` are fields of the author's container.
- CSAF: `under_investigation` promises a result in a later release of the document. `known_affected` needs an action statement. `known_not_affected` needs a justification or an impact statement.
- VEX: the five justifications rest on what the supplier knows about the code. A disabled port counts only where the user cannot enable it.

## 2. Method

- Trial root `/tmp/ac-E/`, deleted at the end. The real state was not touched.
- The products of `tools/fixtures/filled-profile.yaml` are invented, so no real record can match them. I added the made-up estate of 22 products from yesterday's review.
- I removed the PAN-OS vendor list, because its terms limit it to customers.
- Trial result (measured): 454,175 records read, 17,918 rows for 23 components. 12,272 fixed version installed, 2,922 affected, 2,449 cannot tell, 275 not affected. 12 advisories with 37 CVEs.
- Counts over "6 months" use the 90,720 records published from 2026-06-26 to 2026-12-26.

## 3. Question 1: five CVEs from the record to the reader

C = computed and labelled so. A = written by an agent. "Label" says whether the reader sees the origin beside the fact.

| CVE and kind | C | A | Can a reader tell? |
|---|---|---|---|
| CVE-2026-109618, KEV edge flaw with entries | KEV date | Fix, CVSS, Affected, Attacker needs | KEV yes, the rest no |
| CVE-2026-9796, dropped (backfill, no live lead exists yet) | none | description, "No fix on file", drop reason | Drop yes. A closing line says agents decide |
| CVE-2026-125615, dropped 2026-12-02, entry 2026-12-24 | KEV date | Fix, CVSS, Affected, Priority, Do now | KEV and history yes, the rest no |
| CVE-2026-109618 for RHEL 9, vendor list where the record names only PHP | answer, erratum, date | none | Only in `vuln.py explain`, with the source and its date. No public page shows it |
| CVE-2026-111497, library flaw (Brotli) | KEV date | Fix, CVSS, Affected | KEV yes, the rest no |

On `/stream/` the line is clear. Each advisory says "Computed from public records, not reviewed." and each CVE has an evidence line (measured on a trial build with 12 advisories).

A computed fact becomes an agent's claim in three places:

1. **The CVE page.** Fix, CVSS, Affected and Attacker needs come from `cves[]` of an entry (`site/build.py:6026`). No label or source stands beside them. The only computed row carries a label, so a reader may take the rest for record facts (judged).
2. **The composed advisory.** `prompts/computed-advisory.md` step 4 has the agent write the component, the installed version and the target "as a sentence of their own" without a citation. The entry page shows one line, "Admitted by a rule of the profile for F5 BIG-IP, not by triage". It shows no computation time (measured on a trial entry).
3. **After the update.** The computed advisory disappears and the entry stays (`docs/vulnerability-layer.md`). The sentence with the old version then has no expiry (judged from prompt and code, no live case).

**The CVE page can show another product's fix (measured, live data).** `cve_facts` takes `fixed` and `affected` from the newest entry. 28 CVEs stand in `cves[]` of more than one entry and 18 of them have different fix texts. For 6 the page shows a fix for a product the flaw is not mainly about (my reading):

| CVE | The page says | The flaw is in |
|---|---|---|
| CVE-2026-109618, CVE-2026-109619 | Fix: Xerox AltaLink release. Affected: Xerox printers | PHP, with 12 entries (F5, NetScaler, PAN-OS, Cisco and others) |
| CVE-2026-111497 | Fix: December 2026 Critical Security Patch Update. Affected: JD Edwards | Brotli and Node.js |
| CVE-2026-42945 | Fix: per a SAP note | NGINX |
| CVE-2026-90436 | Fix: RSA Authentication Manager 8.9 P4 | Apache Axis, also Confluence and N-central |
| CVE-2025-8088 | Fix: ClamAV and MDaemon | WinRAR 7.13 |

`data/cves.json` carries the same Xerox text for CVE-2026-109618 (measured). The docstring says the STIX bundle uses the same rule (read, not compared).

## 4. Question 2: names and matching

**Sample (measured, seeded random, judged by me against the records): 148 records.**

| Group | Records | Right | Wrong | Missed |
|---|---|---|---|---|
| Exact name match | 44 | 44 | 0 | 0 |
| Near miss, keyword hit only | 104 | 94 | 0 | 7, plus 3 where the record does not name our branch |

"Right" for a near miss means that the layer left it out or asked. Examples are other products of the vendor, FortiManager, Edge and TYPO3 extensions. The sample tests the name, not every version answer. A wider check of the version answers found the BIG-IP defect below.

| Mechanism | Cases | Size (measured) |
|---|---|---|
| Platform text compared as a whole string | .NET Framework on Windows 11 24H2 (3 in the sample) | 29 of 52 CVEs from 2024 to 2026 have no row. Top score 8.8, none in KEV |
| Part of the product under its own name | PaperCut Print Provider (3), Veeam Enterprise Manager (1) | Only listed in `show` as "is one of them yours?" |
| The branch is in the product name | Keycloak 26.4 against 26.6 (3 unclear) | 75 CVEs in 6 months name only 26.6 and give no row |
| The record names the library, not the appliance | PHP2Shell on BIG-IP, NetScaler and PAN-OS | 8 true misses against our own entries |

**False "affected" on BIG-IP (measured).** 41 of 103 affected rows for BIG-IP 17.5.1.3 are wrong by the record itself.

- F5 writes one range for each branch. "13.1.0 to *" means that branch 13.1 gets no fix. The engine reads it as every later version.
- In 22 of the 41 the same record calls a later branch, up to ours, unaffected. Example CVE-2025-35995: "unaffected 17.5.0 to before *", and the answer is "affected, no fixed version for this branch".
- In 19 a later branch has its own fix. CVE-2023-22281 says in its description "17.0.x before 17.0.0.2 … and all versions of 13.1.x".
- Mechanism: `tools/vuln_engine.py` returns `open-range` for any range that holds the version before it looks at the unaffected ranges.
- None of the 41 is in an advisory today. They fill the list under "no fix named".

**Record fields that the layer drops (measured, 6 months).** `trim()` in `tools/vuln_sources.py` keeps six fields for each product.

| Dropped field | Records with it |
|---|---|
| `cpeApplicability` by the author | 30,528 (33.7%) |
| `packageURL` | 10,539 (11.6%) |
| `cpes` in `affected` | 10.5% |
| at least one of `solutions`, `workarounds`, `configurations` | 13,113 (14.5%) |

- The docs reject CPE on a measurement of NVD's CPE (47 of 893). They did not measure the author's own CPE in the record.
- ADR 0045 says a record "has no field for what the vendor asks besides the update". The schema has three.
- Result, live in the trial: the FortiGate advisory says for CVE-2026-126253 that the record "names no fixed version for the branch of 7.4.12". The record's `solutions` says "Upgrade to FortiOS version 7.4.13 or above". The advisory's target reads "after 7.4.13", which is no version.
- For FortiOS, 41 of 74 branch rows of 6 months have their fix only in `solutions`.

**Reach (measured).** 42 of 224 critical and high vulnerability entries since 2026-06-26 (19%) concern a product of the naming table. `vuln.py name` gave a product id for 37 of 92 inventory-style names that I wrote myself, so that share is only a hint.

**The target can lie below a known fix (measured).** For BIG-IP 17.5.1.3 the trial names 17.5.1.10 as an update for exploited flaws. The store's own entry `2026-10-29/f5-big-ip-php2shell-k000163821-critical-releases` names 17.5.1.11 for two KEV flaws. The record of those two names only PHP, so BIG-IP has no row for them. `show` can name this gap only through the `bundles` field, and 3 of 24 products have one. BIG-IP and NetScaler have none.

**`explain` gives wrong reasons (measured).** For CVE-2026-98432 and CVE-2026-99362, both kernel flaws, it says "no row" and offers three reasons (`tools/vuln.py:883`). None is true. Red Hat's file says that an erratum before the last update fixed them. 5,960 CVEs are in this group.

## 5. Question 3: can the layer say "not affected"?

Yes, in the cases below. ADR 0045 is right that a comparison must never say it.

| Basis | Safe? | What the organization configures |
|---|---|---|
| The vendor says so for this product and branch | Yes, as reliable as the vendor. In use: 275 rows | product, version, date |
| The package is not in a complete package list (`component_not_present`) | Yes, while the list is complete and fresh | full package list with a date |
| The vendor states a condition in `configurations` and a person states that it is not met | Only as that person's answer, with name, date and expiry | a feature flag, for example "LSVPN not used", with a date |
| Version at or above the fix | No. The vendor may ask for more. The present wording is right | none |
| Silence of a record or list, or a branch it does not name | Never | none |
| Own firewall, segmentation or "not on the internet" | Never. It lowers urgency and can change | none |

The third row is the one worth building. For PAN-OS, 14 of 30 records of 6 months state a real condition. CVE-2026-0283 concerns only firewalls with LSVPN and gives the command that shows it. The platform should ask the question and store the answer. It should not draw the conclusion alone. "Without ever being wrong" is not reachable for any row, because a vendor or a list can be wrong.

## 6. Question 4: CSAF or VEX out of the platform

I converted all 12 trial advisories to CSAF and checked them against the official JSON schema (measured).

- As the platform holds them: 0 of 12 valid. The table's CPE strings stop after the product, and the schema wants all parts.
- With the CPE completed by the version, and with placeholders for the fields marked "no": 12 of 12 valid.
- I did not run a CSAF validator for the profile tests of section 6.1.27.

| Mandatory field | Can the platform fill it today? |
|---|---|
| `document/category`, `csaf_version`, `title` | Yes, fixed values and the advisory's component |
| `document/publisher` category, name, namespace | No. An instance must state who issues it. `user` fits |
| `tracking/id` | Yes, the advisory id |
| `tracking/version`, `revision_history`, `status` | No. Advisories are computed anew and no version is kept |
| `tracking/initial_release_date` | No. Only `computed_at` of the last run exists |
| `tracking/current_release_date` | Yes, `computed_at` |
| `product_tree` | Yes, after the CPE is completed |
| `vulnerabilities/cve`, `notes` | Yes |
| `product_status` | Yes for affected and fixed. No for "cannot tell" |
| action statement for affected | Yes with a fix. Without one the platform must write `none_available` |
| justification for not affected | No. The reason is free text and not one of the five labels |

- The site already labels a field "CSAF status" (`site/cve_stream.py:89`). It maps "cannot tell" to `under_investigation`. That would claim 2,449 investigations that nobody runs.
- An entry cannot be exported. `cves[].fixed` is free text (median 50 characters, 243 of 649 rows since 2026-09-27 hold several statements).
- The public example has no products, so an export has a use only in an instance. No reader has asked for it (judged).

## 7. Question 5: what the analyst still does by hand

| Step | Who does it today | Could the platform? |
|---|---|---|
| 1. Is it in my estate? | The analyst, on the public page. The layer, for configured products with a table rule | From configuration |
| 2. Which version runs? | The layer, from the version a person entered | From configuration, as fresh as its date |
| 3. Does the vulnerable feature run? | The analyst reads the advisory | Half. The record's condition can be quoted. The answer is a person's |
| 4. Is it reachable? | The layer uses an exposure flag | From configuration. The live state is ruled out |
| 5. Is it exploited? | The page (KEV, CISA, entry) | Done |
| 6. What is the fix for my branch? | The analyst, when the page shows another product or "after X" | Yes, mostly from fields it drops today |
| 7. Is there a workaround? | The analyst | Yes, `workarounds` can be quoted |
| 8. Was I attacked already? | The analyst, with the entry's Detection line | Ruled out |
| 9. Who owns it? | The analyst | Possible with an owner role for each product |
| 10. Ticket | The analyst | JSON exists (`data/cve-stream.json`). A CSAF export is possible |

Steps 3, 6 and 7 are the cheapest to take over, because the data is in records the layer already reads.

## 8. Findings, ranked by effect on a reader

1. **The CVE page shows the fix of another product.** 6 CVEs, among them the PHP and Brotli flaws. It is public today. `site/build.py:6026`.
2. **An update target can lie below a fix the store names.** BIG-IP 17.5.1.10 against 17.5.1.11 for two KEV flaws.
3. **41 of 103 BIG-IP "affected" rows are false.** `tools/vuln_engine.py`, open range.
4. **The layer says "names no fixed version" where the record names one.** It drops `solutions`, `workarounds` and `configurations`.
5. **29 of 52 .NET Framework flaws on Windows 11 24H2 have no row**, and `show` does not say so.
6. **`explain` gives false reasons** for 5,960 Red Hat CVEs.
7. **Agent facts on the CVE page have no origin label**, and an estate sentence in an entry has no expiry.
8. **A branch in the product name gives silence** (Keycloak, 75 CVEs) where other products get "cannot tell".
9. **"CSAF status: under_investigation" is not what CSAF means.**

What holds: 44 of 44 exact names right, no "not affected" by comparison, evidence on every row, and the clear label on `/stream/`.

## 9. Proposals

Costs are judged. None adds a step or tokens to a fire. Each needs tests in the same change.

| No | Change | Replaces | Cost | Could break | The one test |
|---|---|---|---|---|---|
| P1 | On a CVE page with several entries, list Fix and Affected per entry with a link and "from the entry" | The "newest entry wins" rule for `fixed` and `affected` | Small to medium, page and STIX | Consumers of `fixed` in `data/cves.json` | CVE-2026-109618 shows PHP, F5 and Xerox each with its own fix |
| P2 | Join entries to configured products by CVE and product id. If the record names another vendor, make a "cannot tell" row that links the entry | The hand-kept `bundles` field | Small to medium | A few extra questions. The filter gave 8 of 8 true in 6 months | BIG-IP 17.5.1.10 shows the entry for CVE-2026-109618 as open |
| P3 | An open range holds only its own branch when the same row names a higher branch | The present reading of `*` for products with a branch depth | Small | A vendor that means "all later versions" would become "cannot tell" | The 41 rows leave "affected" and the 11 open 17.5 rows stay |
| P4 | Keep `solutions`, `workarounds` and `configurations` for matched rows and quote them | The sentence "names no fixed version" and the fixed note, where the field has text. Part of `more_than_update` | Medium. One full re-read of the list, about 5 to 8 minutes | Generic texts such as "none" need a filter | The FortiGate advisory quotes 7.4.13 |
| P5 | Compare the platform by prefix | The exact string compare | One line | "Version 24H2" of another edition, so test Server names too | 52 of 52 .NET rows |
| P6 | `explain` reads the reason from Red Hat's file | The three guessed reasons for these CVEs | Small | Nothing known | CVE-2026-98432 names its erratum |
| P7 | A record that names only another branch in the product name gives `branch-not-listed` | The line in `show` "No name rule" | Small | 75 more questions for Keycloak | CVEs that name only 26.6 show "cannot tell" for 26.4 |
| P8 | Remove the "CSAF status" row from the page until an export exists | The row and the wrong claim | Very small | A consumer of `vex_status`, if one exists | The word is gone from `/stream/` |

Order: P1, P2, P3, P4, then P5 to P8. ADR 0045 needs a new record with P4, because its reason about missing fields is wrong.

I do not propose a CSAF export now. It needs a publisher identity, kept versions and a consumer. If an instance asks, section 6 is the list.

I do not propose matching by CPE or purl. Exact names gave no wrong match. The author's CPE could suggest names to the person who fills the profile.

## 10. What I could not test

- A live stream lead or a live rule advisory. The store has none, so both come from a trial build.
- The BIG-IP answers against F5's own advisory pages. I used the record's ranges, and its description in some cases.
- Whether PaperCut's Print Provider ships with every MF server. I judged it from the bulletin.
- PAN-OS with the vendor's list.
- Whether other products have the open-range defect outside this estate. In the estate only BIG-IP has it.
