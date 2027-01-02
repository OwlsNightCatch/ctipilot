# 0082. A lead by score starts at full control without a login or a click

- **Status:** superseded by 0089
- **Date:** 2026-12-31
- **Deciders:** operator ("Tighten it", 2026-12-31, on recommendation 1 of the audit of 2026-12-27). The new bar was measured and chosen in the session that ran the audit

## Context

[0072](0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md) shipped the rule `severe-over-the-network-without-a-login`: a score of 9.0 or higher, over the network, without a login. It made nearly all leads. In the replay of 2026-12-01 to 12-31 it brought 904 of 966, 32.2 leads a day against a limit of 30 a fire, with more than 30 on 15 of 30 days. The first three fires that read leads (12-28, 12-29, 12-31) got 73, of them 68 from this rule, and the last one left 107 leads with 169 CVEs waiting.

## Decision

The rule is replaced by `most-severe-over-the-network-without-a-login-or-a-click`: `cvss >= 9.3 + network + no-privileges + no-user`. In CVSS 4.0 a flaw that gives full control over the network, without a login and without a click, scores 9.3, and in 3.1 the same flaw scores 9.8. So the bar means one thing in both versions. No other rule, limit or product group changes. A listed product keeps its leads from 9.0 on, by `severe-in-a-well-known-product`, and an exploited flaw is a lead at any score.

## Consequences

The replay, one fire a day and 30 leads a fire:

| | 9.0 and higher (before) | 9.3 without a click (now) | 9.8 |
|---|---|---|---|
| Leads a day, 2026-12-01 to 12-31 | 32.2 | 24.5 | 15.3 |
| Most that wait, and at the end | 99, 89 | 51, 29 | 12, 0 |
| Leads a day, 2026-11-27 to 12-27 | 28.7 | 21.9 | 14.1 |
| Most that wait, and at the end | 100, 45 | 51, 0 | none at the end |
| Leads a day, 2026-10-28 to 11-27 | 28.9 | 21.3 | not measured |
| Entries of the store with a CVE of the old rule that no lead rule names any more, of 56 | 0 | 5 | 17 |

The five are GeoServer, iCagenda, Regular Labs Library, Imperia CMS and REDCap, all with a score of 9.2. The entries on GeoServer and iCagenda are older than the lead. In the first three fires, every lead of the old rule that ended as an entry or an update still has a flaw that a lead rule names. Of the 169 CVEs that wait, 72 end at the next read and 97 stay.

What is given up: a flaw below 9.3 in a product that is not on the list, and one that needs a click, come only through the research of a fire. The gate still questions the drop of a flaw from 9.0 on (`questioned_drop_cvss`). The load is smaller and not small: a week with many severe records can still fill the queue.

## Alternatives rejected

- **A bar of 9.8:** half the leads, but most flaws that are scored in CVSS 4.0 alone drop out. It loses 17 of the 56 entries, among them SOGo, authentik, Proxmox VE, Evidian Web Access Manager and XWiki.
- **9.8, or 9.0 with a public exploit:** 19.0 leads a day, and 13 of the 56 entries lost.
- **CISA's words `automatable` and `total` as a condition:** 26.0 leads a day from 9.0 on. CISA gives both to more than half of the flaws it has assessed here, so they narrow little, and each lead waits for the assessment.
- **An age bound of 90 days on top:** nearly every lead is a new CVE, so it takes out 4 of 734 leads.
- **A well-known product as a condition:** that rule exists already. Alone it would hide every product that is missing on the list.
- **A higher `leads_per_fire`:** it moves the load to the fires instead of removing it.

## Reopen when

Leads wait after every fire for two weeks, or a flaw between 9.0 and 9.2 that no rule named is exploited later in a product the audience runs. Then look first at the list of well-known products: a product on it keeps the bar of 9.0.

## Links

Amends [0072](0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md) · [0071](0071-every-cve-is-a-row-and-a-rule-chooses-the-leads.md) · `config/vulnerability-rules.yaml` · `docs/vulnerability-rules.md` (example 3 is the bar of 9.8) · `docs/audits/2026-12-27-quality-audit.md` section 9, item 1
