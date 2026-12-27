# Lane w3-c: the two rules and the list of well-known products

**Files changed**

- `tools/vuln_known.py` (new): the list, `load_list`, `Known.match`, `mark`, `pick`, `vendor`, both rules, `ENTRY_RULE_ON`, `LEAD_CLAUSES`, `texts(on)`, `LEAD_TEXT`, `ENTRY_TEXT`.
- `config/well-known-products.yaml` (new): 12 families, each with `admits`. The marks are those of D19, see below.
- `config/fork-manifest.yaml`: the line of § 5.
- `tools/vuln_rules.py`: `priority()` and the key are gone. `placed()` sorts exploited first, then by the highest score.
- `tools/test_vuln_known.py` (new), written before the code.

**Tests:** `JINA_API_KEYS= JINA_API_KEY= python3 tools/test_vuln_known.py`: 22/22 passed. `tools/test_fork_sync.py`: 29/29 passed. `tools/test_vuln.py`: 125/127, the two failures are the priority tests that set A replaces (see "For set A").

## For set A

- `tools/vuln.py`, `kept_advisories`: drop `"priority"` from the required keys. Until then every stored advisory file counts as damaged, is computed anew, and **loses the notes of `advisory-wait`**. `vuln.py`, the print of `advisories`: `a['priority']` raises a KeyError.
- `tools/test_vuln.py`: `test_a_computed_advisory_says_only_what_the_records_say` and `test_an_advisory_goes_to_an_entry_an_update_or_waits` still ask for a priority.
- `load_list()` raises `ValueError` and names everything wrong. `vuln.py check` should call it and print the message.
- `entry_rule(row, products=None)` and `lead_rule(row, returned=False, own=False, products=None)`: without `products` the shipped list decides. `replay --list FILE` passes `load_list(FILE)`.

## Deviations from the contract

1. **Optional argument `products`** on both rules. A row holds only the family's key, so the mark has to come from a list.
2. **`ENTRY_RULE_ON = False`** gives the lead rule name `known-product`, the same as a high score at a product marked `exploited`. `ENTRY_TEXT` then says that the rule is switched off.
3. **Validation.** "No term is a part of another term of the same vendor" fails the contract's own list (`ios` and `ios xe`, `jira`, `firefox esr`). Built instead: the longest match wins, and the same term twice for one vendor is an error, also across families.
4. **Four double lines dropped**, because the vendor table already joins the spellings: Jenkins Project, Synacor, ManageEngine, and `net framework` beside `.net framework`. No match changes.
5. **Spellings corrected.** I read all records since 2022 (263,954, public CVE list) against the list. These listed products could not match as written, and do now: NetScaler ADC, Gateway and Console (since 2025 the record says vendor NetScaler, product ADC), PostgreSQL, Dovecot (Open-Xchange), LibreOffice (The Document Foundation), WordPress (WordPress Foundation, WordPress.org), TrendAI Apex One, Veeam Backup and Recovery, TYPO3 as `typo3`, PeopleSoft PT PeopleTools, S/4 HANA with a space, Proxmox (`pve manager`, `pmg api`), CyberArk Software, OneIdentity. No product was added that the list did not mean.
6. **A record without a vendor** (`n/a`) matches when the product's name starts with a listed vendor. PostgreSQL's 110 records and older VMware ones are written that way. 320 records since 2022 match through it. `n/a | WordPress Gallery Plugin` does not. An advisory of GitHub (`composer:typo3/…`) still never matches.
7. **Two vendors have no record since 2022**, Kaseya and Rubrik. The lines stay. The test names them.

## Expected replay

Marks of decision D19, vendor-run services left out. Grouping: vendor, family and day, then findings of one day that share an advisory address without a CVE id are joined. The CVE list was read day by day. Exploitation came from KEV and CISA's assessment inside the records. EUVD, Microsoft (with it `no_action`) and GitHub were not read. "New" means that no entry of today's store holds one of the CVEs.

| | 11-27 to 12-27 | 10-28 to 11-27 |
|---|---|---|
| CVEs that met the entry rule | 180 | 183 |
| **Findings a day** | **2.47** (74) | **2.30** (69) |
| **New a day** | **1.07** (32) | **0.90** (27) |
| With exploitation, of these new | 22, 6 | 14, 0 |
| Largest day | 11 (12-09) | 13 (11-11) |
| Without the join by advisory: findings, new | 2.47, 1.07 | 2.37, 0.97 |
| Every mark `entry`: findings, new | 2.73, 1.33 | 3.03, 1.63 |

By family, findings and new:

| Family | Window 1 | Window 2 |
|---|---|---|
| network-edge | 11, 2 | 10, 2 |
| remote-access | 3, 1 | 7, 1 |
| identity | 8, 2 | 4, 2 |
| mail | 5, 1 | 5, 0 |
| virtualization | 1, 1 | 5, 2 |
| operating-systems | 6, 3 | 3, 2 |
| browsers | 1, 1 | 2, 0 |
| office | 4, 2 | 5, 2 |
| backup | 3, 1 | 3, 1 |
| databases | 5, 2 | 3, 1 |
| developer-platforms | 17, 9 | 11, 7 |
| management | 10, 7 | 11, 7 |

**The mark on Microsoft 365 Apps changes no number.** Each of the five Office flaws of the two windows names Office LTSC 2021 and 2024 beside it, and those stay `entry`. So a severe Office flaw still makes an entry. To make them leads, `office 2016, office 2019, office ltsc` would need the mark as well. That is the operator's call.

## After the first return: D19, vendor-run services, `no_action`

- **Marks:** `admits: entry` or `admits: exploited`. A line of the list may carry its own: `"Apple | macos, ios | admits: exploited"`. It wins over the family's. `load_list()` rejects any other value. `exploited` stands on browsers, Microsoft 365 Apps and Apple's macOS, iOS and iPadOS. My proposals of the first return are settled by it.
- **`vendor_run:`** at the end of the list names services that the vendor runs and patches itself. They never match: SharePoint Online, Outlook.com, Adobe Experience Manager as a Cloud Service and its Forms Cloud Service, Apex One as a Service, Ivanti Neurons for ITSM (Cloud), Splunk Enterprise Cloud, Cloud NGFW (it stood in the first list), Webex Meetings, Webex Contact Center, CyberArk Identity Management, OneLogin. What is installed beside them still matches, each with a test. Left in, because the customer has a task: FortiManager Cloud and FortiAnalyzer Cloud, SAP Commerce Cloud, Commvault Cloud, Conjur Cloud (edge). Read from product names and what I know of the services, not from each vendor's page.
- **`no_action`:** no entry. Exploited it is a lead. A 9.8 reachable without a login is still a lead by the score clause, as the order asked ("unless another lead clause holds").

**For set A, in place of the points on `match` above**

- `build` calls `Known.pick([(vendor, product), …])` with every affected product and writes **that pair** into the row's `vendor` and `product`, and `known` from `match`. Both rules read the mark from the row's `vendor` and `product`. `pick` prefers a product with the mark `entry`: one Office flaw names Microsoft 365 Apps before SharePoint Server, and the server decides.
- `build` copies `no_action` into the row. § 1 has no such key.
- `group` takes `Known.vendor(vendor, product)`, one name for every spelling, and `row["known"]` for the family. `match` alone does not give the vendor.
- `Known.admits(family)` is gone, `Known.mark(vendor, product)` replaces it. For the page: `Known.families`, and `split(line)` gives vendor, products and mark of a line.

**Skills used:** `engineering:testing-strategy`. `engineering:debug` was not needed.

**Not done:** the test that a listed product never counts as configured is static. It checks that the threat model, the scope rules, the profile reader, the engine and the coverage lookup do not read the list. `vuln.py update` and the prompts are not covered by it.

**Confidence:** high on the rules and the matching, medium on the findings a day.
