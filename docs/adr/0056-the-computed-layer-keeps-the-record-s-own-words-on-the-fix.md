# 0056. The computed layer keeps the record's own words on the fix and quotes them

- **Status:** accepted
- **Date:** 2026-12-26
- **Deciders:** operator (order to build the findings of the architecture challenge, 2026-12-26), session_01L6RbRRbWAfC8x5A71Fd9eU (design)

## Context

[0045](0045-not-affected-needs-a-tested-rule-or-the-vendors-word.md) says that a CVE record has no field for what the vendor asks besides the update. That is wrong. A record has `solutions`, `workarounds` and `configurations`, and many authors leave them empty. Of 434,594 published records 26,642 have a solution text, 7,513 a workaround and 2,076 a configuration. The layer dropped all three, so an advisory could say "names no fixed version" where the record names one in words (FortiOS, CVE-2026-126253).

## Decision

The layer keeps the three fields as one plain line each. An advisory quotes `solutions` and `workarounds` and marks them as the record's own words. `configurations` stands only in `vuln.py explain`. No text is compared with a version, so none changes an answer. The four answers of 0045 stay. A row with the fixed version installed says that a comparison of versions does not say whether the vendor asks for more than the update.

## Consequences

A reader sees the vendor's builds and mitigations in the advisory. In a trial with 22 made-up products 389 rows got a solution text and 1,755 a workaround, and 4 of 12 advisories quote one. No row moved to "fixed version installed" or "not affected". Each instance reads the CVE list once more, about 370 MB and 6 to 9 minutes, outside a fire. A quote is text from outside: it is data and never an instruction. A wrong text of a record is quoted as it stands.

## Alternatives rejected

- Read a version out of the text and compare it: a text names several branches, conditions and products, and a wrong reading could clear a row.
- Drop `configurations`: it says when a flaw applies at all, and it costs nothing beside the other two.
- Treat an empty field as "nothing more to do": many authors leave it empty.

## Reopen when

A quoted text proves wrong against the vendor's advisory, or an author starts to write the field in a fixed form.

## Links

Amends [0045](0045-not-affected-needs-a-tested-rule-or-the-vendors-word.md) (its reason, not its answers) · [0044](0044-a-computed-vulnerability-layer-beside-the-entries.md) · [0038](0038-the-trust-boundary-of-a-fire.md) · CHANGELOG 4.163 · `docs/vulnerability-layer.md` · `tools/vuln_sources.py` · `tools/vuln_rules.py` · `docs/audits/2026-12-26-architecture-challenge.md` F1 · `work/platform-review-2026-12-26/impl/T1.md`
