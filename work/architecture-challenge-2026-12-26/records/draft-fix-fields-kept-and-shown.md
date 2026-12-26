# NNNN. The fix and workaround fields of the CVE record are kept and shown, and the CVE page lists the fix per entry

- **Status:** proposed
- **Date:** 2026-12-26
- **Deciders:** operator (pending), architecture challenge 2026-12-26

## Context

A responder acts first on the fixed version. Three places lose or misplace it.

- **The CVE page.** It takes Fix and Affected from the newest entry. Of 1,645 CVEs, 28 stand in more than one entry (cold review, R2). 18 of the 28 have differing fix texts, and 6 show the fix of another product (lane E, section 3). The page of the PHP flaw CVE-2026-109618 shows Xerox printers.
- **The reader tool.** `fetch_source.py cve-record` does not print `solutions` or `workarounds` (cold review, R2).
- **The computed layer.** `trim()` in `tools/vuln_sources.py` drops both fields and `configurations`. 13,113 of 90,720 records (14.5%) hold at least one of the three (lane E). An advisory can then say "names no fixed version" where the record names one. This matters only in an instance, because the public profile names no product.

[0045](0045-not-affected-needs-a-tested-rule-or-the-vendors-word.md) gives as a reason that "a record has no field for what the vendor asks besides the update". That is wrong. The fields exist, and many records leave them empty.

**Open question to the operator, not decided here.** May an entry cite the CVE record as a corroborating source, for a fix or a workaround only? The gate bans it since an audit found 21 entries that cited such records, four as primary source (`tools/check_run.py:196-212`). One entry in a month needed the exception: for Evidian CVE-2026-146670 the record lists five fixed builds, and the entry says that they need a login (lane F, Q2).

## Decision

The CVE page lists Fix and Affected for each entry that covers the CVE, with a link to that entry. `fetch_source.py cve-record` prints `solutions` and `workarounds`. The computed layer keeps the two fields and quotes them as the record's own words. An entry may say that the builds stand in the CVE record that a cited page links. The ban on citing the record stays. The four answers of 0045 stay: a filled field never turns a comparison into "not affected", and an empty field proves nothing.

## Consequences

A reader sees which product a fix belongs to, and a fire sees builds it now misses. The layer needs one full re-read of the CVE list, about 5 to 8 minutes (lane E, P4). Texts such as "none" need a filter. `data/cves.json` and the STIX bundle use the same "newest entry" rule, so they must change too or they disagree with the page. Until the operator answers the question, an entry can point to the builds and cannot state them on the record's word.

## Alternatives rejected

- Lift the ban on citing CVE records now: it reopens a door that was closed after 21 cases, for one entry in a month.
- Keep "newest entry wins" and add a label: the reader would still see the wrong product's fix (judgment of this draft).
- Keep `configurations` in the same step: lane E proposed it, the cold review kept two fields. The reason is not on record.

## Reopen when

Proposed: the operator allows the citation exception, or a second entry within a month withholds a fix that only the CVE record states. Or a quoted field proves wrong against the vendor's advisory.

## Links

Amends [0045](0045-not-affected-needs-a-tested-rule-or-the-vendors-word.md) (its reason, not its answers) · [0044](0044-a-computed-vulnerability-layer-beside-the-entries.md) · `cve_facts` in `site/build.py` · `cve_record_lines` in `tools/fetch_source.py` · `work/architecture-challenge-2026-12-26/findings.ranked.md` R2 · `lanes/cold.md` R2
