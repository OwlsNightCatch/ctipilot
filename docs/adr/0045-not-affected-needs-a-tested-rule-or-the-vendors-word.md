# 0045. Only a statement of the vendor or a person says "not affected", a comparison says "fixed version installed"

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** session_01L6RbRT2QeEauGKTr7kDpoJ (platform review)

## Context

The computed layer ([0044](0044-a-computed-vulnerability-layer-beside-the-entries.md)) tells a team whether an update is needed. A false "affected" costs a check. A false all-clear leaves a hole nobody looks at again. CVE records are written in many ways: ranges that overlap, branches that are not named, single versions without an end, hotfix builds outside the order, versions counted in years, a default of affected. And a record has no field for what the vendor asks besides the update. A first version of the layer had three answers and said "not affected" after a comparison, without a statement of the vendor. Its author and two cold reviews found it wrong in five ways.

## Decision

There are four answers, each with a reason from a fixed list and the field of the source it rests on.

- `affected`.
- `fixed-installed`, shown as "fixed version installed, by the record". The version is at or above the fix the record names for its own branch. It needs a record by the product's usual author, a version rule somebody compared with the vendor's own advisories and fixed as tests, one of them at a hotfix or build boundary, a version checked in the last 180 days and a CVE list read in the last 48 hours. For Red Hat packages the date of the last full update against the date of the erratum takes the place of the version, at any age of that date. The row always says that the record does not state whether the vendor asks for more than the update.
- `not-affected`. Only from a statement: the vendor's for this product, or the answer of a person of the organization, valid for at most 12 months.
- `cannot-tell`. Everything else, with what settles it. Any doubt in the comparison belongs here: a bound that names the release and not the build, a part or a similar name beside the product in the same record, a later fix named in the own branch, a record that says nothing about the own branch or release line, a source that could not be read.

A table field (`more_than_update`) holds the CVEs for which a vendor is known to ask for more than the update. At or above the fix their rows are `cannot-tell`, below it `affected` with the hint that the update is not enough. An exploited flaw that only a comparison found fixed stays in a list to confirm once with the vendor, in full for flaws published or listed by CISA in the last 365 days and for records a third party writes, as a count for older ones. A new fix for an old flaw stays invisible, because no field of the record states it.

## Consequences

On 2026-12-25, 14 of 24 products in the naming table have a tested rule. The others can be affected or open, so a patched FortiGate still shows questions until somebody compares its rule with the vendor. For 22 made-up products the full CVE list gave 1,745 rows affected, 12,014 with the fixed version installed, 276 not affected by a statement of the vendor and 2,347 open. CVE-2024-38202 joined the table after that run and moves one row (Windows Server 2022) from the second group to the last.

**Five classes of false all-clear were found, none by the first tests**, which had passed 48 cases checked by hand and 165 rows compared with vendors.

| Class | Case | What stands against it now |
|---|---|---|
| 1. The vendor moved the fix later and left the record | vCenter, CVE-2024-38812, 8.0 U3b to 8.0 U3d | `corrected` for known cases, the list to confirm for exploited ones. No reader of records can see it |
| 2. The record holds the lowest hotfix as the bound and the others as changes | PAN-OS, CVE-2025-0108 and CVE-2025-0111, both exploited | Every fix of the branch is read, vendor cases at hotfixes, the second reader |
| 3. A row for a part or a similar name in the same record was dropped | .NET Framework beside Windows | Such a row makes the answer `cannot-tell`, the second reader |
| 4. The record names the release and the advisory the build | Veeam, 12.3.2 against 12.3.2.4465 | `cannot-tell` when the bound is only the beginning of the version, the second reader. Veeam has no tested rule, because four of its records say less than the advisory |
| 5. The version is fixed and the vendor asks for more than the update | PaperCut CVE-2026-94182, TYPO3 CVE-2026-125165, Windows CVE-2024-21302, CVE-2024-38202 and CVE-2026-0386, Tomcat CVE-2024-56337 | The word: a comparison no longer claims "not affected", which stays with the vendor and a person. `more_than_update` for known cases, the list to confirm |

The second reader (`tools/vuln_readback.py`) shares no code with the engine, and it shares the input: the rows, the names beside them and the branch depth come from the engine and the table. It can only take an answer back. `vuln.py readback` runs it over every stored record next to every fix, and with the current code the full list gives no contradiction. It helps against classes 2 to 4 and never against 1 and 5.

The comparison itself was measured against the vendors in the last review: 19,294 pairs of CVE and product of Microsoft, 26,521 answers for Tomcat, and advisories of vCenter, NetScaler, TYPO3, PaperCut and SEPPmail, no wrong bound. The cleared PAN-OS answers were compared with 59 advisories before that, none was wrong. That says the version is right. It does not say that the update is enough.

## Alternatives rejected

- Two answers: whatever cannot be read would have to become one of them, and both are wrong.
- A confidence value: nobody can act on 70%, and it hides why.
- "Not affected" by a comparison under a tested rule, as the first version had it, without the vendor's word: class 5 cannot be seen in any record.
- Every `tested` date emptied, so that only a statement of the vendor clears: thousands of rows become questions, although the comparison is right.
- "Not affected" whenever no range matches and the vendor says nothing: an unnamed branch is then an all-clear.
- Trusting the CPE ranges of NVD where the record is thin: written by somebody else, often without the hotfix level.

## Reopen when

A version is found wrongly read as fixed, which also removes the `tested` date of that product the same day. Or the CVE record gains a field for what a vendor asks besides the update. Or the vendors of the most frequent open questions publish VEX statements that answer them.

## Links

`docs/vulnerability-layer.md` · `REASONS`, `_guard`, `_corrected` and `more_than_update` in `tools/vuln_engine.py` · `tools/vuln_readback.py` · `tools/fixtures/vuln/cases.json` · `tools/test_vuln.py` · [0044](0044-a-computed-vulnerability-layer-beside-the-entries.md)
