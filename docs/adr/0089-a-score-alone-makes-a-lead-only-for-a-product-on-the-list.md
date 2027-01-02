# 0089. A score alone makes a lead only for a product on the list

- **Status:** accepted
- **Date:** 2027-01-01
- **Deciders:** operator ("Ensure that the CVE watch leads and searches only highlight relevant CVEs, check that these are relevant and maybe tighten the rules and loose them for known products or attack surface. Ensure this is all in config.", 2027-01-01). The rules were measured and chosen in the interactive session of 2027-01-01

## Context

[0082](0082-a-lead-by-score-starts-at-full-control-without-a-login-or-a.md) set the rule `most-severe-over-the-network-without-a-login-or-a-click`: a score of 9.3 or higher, over the network, without a login and without a click, in any product. It rejected a well-known product as a condition, because "alone it would hide every product that is missing on the list". One day later there is evidence on what that rule brings.

The replay of 2026-12-02 to 2027-01-01, one fire a day, with every lead kept and compared with the CVEs of the store's entries: the rule made 630 of 733 leads. 578 of them named a flaw that no other rule raised, and 23 of those (4%) have an entry, 10 in a high or critical one. `state/cve_history.jsonl` says what the fires did with the flaws that this rule and the rule before it raised: 111 dropped at the gate, 65 ended when the bar moved to 9.3, 4 duplicates, and 1 admitted, because it was exploited. So nearly all that this rule alone raised ended without an entry, and a listed product had no lead below 9.0.

## Decision

**A score alone makes a lead only for a product on the list of well-known products.** The rule `most-severe-over-the-network-without-a-login-or-a-click` is removed. Two lead rules are new:

- `high-over-the-network-in-a-well-known-product`: `known-product + cvss >= 7.0 + network + not group = vendor-run + not no-action`. Beside it `severe-in-a-well-known-product` stays, from 9.0 on however the attack comes in.
- `most-severe-and-likely-exploited`: `cvss >= 9.3 + network + no-privileges + no-user + epss >= 0.05`, in any product.

A product that is not on the list gets a lead when somebody exploits its flaw (`exploited-anywhere`, unchanged), or when the flaw meets the second rule. Everything else about it comes through the research of a fire.

**The rules about own products are looser than those about the list.** `own-exposed-and-severe` (9.0) becomes `own-exposed-and-high` (`open + exposed + cvss >= 7.0`). `own-severe-automatable-with-full-control` becomes `own-severe` (`open + cvss >= 9.0`). `own-exposed-with-a-public-exploit` becomes `own-with-a-public-exploit` (`open + poc`). They hold nothing until the profile names a product.

**Eight products join the list:** Oracle Managed File Transfer, Oracle Internet Directory, Oracle Forms, Evidian Web Access Manager, authentik, SOGo, Pexip Infinity and OTRS. Each has a flaw of 9.3 or higher without a login that a high entry of the window names, and each is a server product that an organization runs itself. A product on the list also falls under the entry rule: an exploited flaw in it, at most 90 days old, gets an entry without triage.

The entry rules, the `ignore` rule and the limits do not change. Every rule, threshold and product stands in `config/vulnerability-rules.yaml` and `config/well-known-products.yaml`, as [0072](0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md) says.

## Consequences

The same replay, with the rules before and now. The GitHub advisory feed could not be read in either run, which costs the rules before about 2 leads. A later run with the rules of now read the feed and gave the same 302 leads.

| | Rules before | Rules now |
|---|---|---|
| Leads a day | 24.4 (733) | 10.1 (302) |
| Most that wait with 30 a fire, and at the end | 51, 19 | 14, 0 |
| Leads one of whose CVEs has an entry in the store | 86 (12%) | 87 (29%) |
| CVEs of entries that a lead names | 108 | 135 |
| Of them in a high or critical entry | 66 | 90 |
| Entries by rule | 40 CVEs in 26 findings | the same |

By rule, now:

| Rule | Leads | With an entry |
|---|---|---|
| `high-over-the-network-in-a-well-known-product` | 148 | 19 (13%), 16 of them high or critical |
| `severe-in-a-well-known-product` | 93 | 43 (46%) |
| `exploited-anywhere` | 34 | 18 (53%) |
| `most-severe-and-likely-exploited` | 18 | 6 (33%) |
| `public-exploit-for-a-well-known-product` | 9 | 1 |

**What is given up.**

- 15 CVEs of entries that a lead named before and none names now. Two are in high entries (LibVNCServer, YOOtheme Pro for Joomla), the rest in notable ones (XWiki, vBulletin, Xen Orchestra, Hitachi HCP, DrayTek Vigor, Chef Infra Server, LemonLDAP::NG). Such a flaw now reaches a fire through its research, or when somebody exploits it. OTRS shows as lost in the window only because its CVE is older than the window: the list matches it.
- A product that is missing on the list is hidden from the score rules, which is what 0082 feared. The answer is the list: a product whose flaw ends in a high or critical entry goes on it.
- `most-severe-and-likely-exploited` counts less than the replay shows. The rule starts only when the EPSS value is there at the read that first sees the score of the flaw. A value that comes later raises nothing, also when the record changes again, because the row before and the row after are asked with the same value. A new flaw mostly has no value yet on the day of its record. The replay knows only the values of today, so the 18 leads and their share with an entry are an upper estimate. Only a lead that waits is asked again at each read.
- While EPSS cannot be read, that rule starts for nothing, and the fire says so. A lead that waits under it waits on: before this record such a read ended it with `rule-no-longer-met`, which no shipped rule could meet because none asked for the value (`tools/test_vuln.py`, `test_a_lead_that_waits_on_an_epss_value_outlives_a_read_without_the_values`).
- An advisory of GitHub without a CVE id is on no list and has no EPSS value. No rule raises it by its score any more.
- The gate still questions the drop of a flaw from 9.0 on (`questioned_drop_cvss`), in any product.

**The leads that wait.** After the read of 2027-01-01T14:36Z, 52 leads with 72 CVEs wait in `state/cve_stream.json`, all raised by the removed rule or the one before it. At the next read each is asked again. A lead whose flaw meets a rule of the file goes on under that rule, for example with an EPSS value of 0.05 or higher. The others end with `rule-no-longer-met` and the note that the rule does not stand in the file any more, as 65 did on 2026-12-31. None of the 72 is in a listed product or exploited today. An ended flaw has its row and its history, and it comes back as a lead when somebody exploits it.

## Alternatives rejected

- **Keep the rule of 0082:** 24.4 leads a day, and 4% of what it alone raised has an entry.
- **The same rule with CISA's `automatable + total`:** 22.8 leads a day instead of 24.4.
- **The same rule with `poc`:** 144 leads in the window, 4 with an entry (3%).
- **The same rule with `epss >= 0.05`:** 29 leads, 14 with an entry (48%). This one is not rejected. It is the rule `most-severe-and-likely-exploited`, which gives 18 leads once the listed products go to their own rules.
- **A bar of 8.0 without a login for listed products** (`cvss >= 8.0 + network + no-privileges`): 61 leads, 6 with an entry. The bar of 7.0 over the network gives 142 to 148 leads and 18 to 19 with an entry, 15 to 16 of them high or critical that no rule named before. The bar of 7.0 was chosen.
- **A higher `leads_per_fire`:** it moves the load to the fires, as in 0082.

## Reopen when

A fire's research finds late a flaw that ends in a high or critical entry, in a product that is not on the list, and no rule had named it: then the product goes on the list. Or leads wait after every fire for two weeks: then look first at `high-over-the-network-in-a-well-known-product`, which brings half of them.

## Links

Supersedes [0082](0082-a-lead-by-score-starts-at-full-control-without-a-login-or-a.md) · amends what ships in [0072](0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md) · [0071](0071-every-cve-is-a-row-and-a-rule-chooses-the-leads.md) · `config/vulnerability-rules.yaml` · `config/well-known-products.yaml` · `docs/vulnerability-rules.md` · `docs/vulnerability-layer.md` (How much it raises) · `tools/test_vuln_rows.py` (`test_a_lead_that_waits_under_a_rule_that_left_the_file_ends_or_goes_on_under_the_rule_that_holds_now`) · the measurement: `work/lead-rules-2027-01-01/`
