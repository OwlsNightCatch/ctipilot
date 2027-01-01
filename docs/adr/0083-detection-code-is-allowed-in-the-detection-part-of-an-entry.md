# 0083. Detection code is allowed in the detection part of an entry

- **Status:** accepted
- **Date:** 2026-12-28
- **Deciders:** operator

## Context

[0001](0001-no-iocs.md) kept detection rule code out of an entry, together with the indicators. [0008](0008-triage-ready-vendor-neutral-entries.md) wrote attacker activity as behaviour "never as rule code" and rejected ready-made detection rules. So a detection engineer got the sign to look for in words and wrote every rule alone, also where a cited page states the behaviour exactly enough for one, or publishes a rule under an open license. The site's hunt page could offer text only, with nothing to match on. On 2026-12-28 the operator decided: "Code for detections is allowed, especially certain queries or similar. Allow this only for the detection / hunting part." The default the operator named for the public setup is a Sigma rule where the sources support one, else the steps of a manual check. On that day no entry of the 1355 on file held a code fence.

## Decision

An entry may carry detection code in one place: a fenced block under an item of the `**Detection:**` list. For that the Detection part of an entry of a fire from prompt version 4.171 on is a list, each item `- <Class>: <sign>` with its citation, the class one of twelve `telemetry_classes` in `site/taxonomy.yaml`. An item carries at most one block, directly below it and indented into it, with no empty line before or inside it, and an item with a block carries its own citation. Only a fenced block is code: an inline span that names a command, a path or a field stays prose and legal everywhere. The fence line names the format and the origin: `<format> derived`, written from behaviour the cited page states, or `<format> source license=<id>`, taken over from that page under the license it states. Without a clear license the page is linked and nothing is copied. The shipped formats are `sigma` and `commands`, the steps of a manual check, which look for signs of the behaviour and never for whether a product is installed. Another format or query language is valid only where `detection.formats` of an organization's profile names it. Code is optional. No block holds a hash, an address, a domain or an attacker-chosen name, and none holds exploit code, a payload or proof of concept steps. Every other part of an entry stays prose. Of 0001 only the words "and no detection rule code" change, and of 0008 only "never as rule code", both for the Detection part alone. The indicator rule holds in full, in prose and in code.

## Consequences

A reader gets a rule or a check that can be read by a tool, with the sentence and the page it rests on beside it. One reader of the form, `detection_items()` in `tools/word_budget.py`, serves the gate, the outline, the claim ledger and later the export, so the structure is stated once. The gate FAILs a block in another place, an unknown format, a `sigma` block that is no whole rule and any indicator in a block, with a scan that exempts no version string and refuses every host-shaped name. The verifier gets one claim per block and compares every field, value and condition with the cited page. An indicator in a block blocks like one in prose. What gets harder: a block is one more place that can say more than its source, and a derived rule is the agent's reading of a page. Nobody runs a rule on live data. The gate checks the structure of `sigma` only, and a format of an organization's own gets the place, the fence line and the indicator scan and no more. The state "checked" is not stored: a `sigma` block that fails the structure check fails the gate, so every published one has passed.

The three reasons 0008 gave against ready-made rules, each answered:

- **They bind the entry to a product.** The shipped formats are a vendor-neutral rule format and plain commands. A product's own language enters only through an organization's profile, in its own instance. The item's sign stays prose in vendor-neutral terms, so the entry reads complete without the block.
- **They age quickly.** The block hangs on one item with its citation and is checked against that page like any claim. A wrong or outdated block is fixed or removed through a changelog record. The risk stays, and it is why code is optional and never asked of an older entry.
- **They break 0001.** The part of 0001 that concerns indicators is untouched and now enforced inside code as well. File, memory and network signatures match indicators by their nature, so they stay out. Only the ban on rule code moves.

## Alternatives rejected

- Code anywhere in the body, or in a changelog section: the operator allowed it for the detection and hunting part only, and one place keeps the gate and the verifier simple.
- A frontmatter field for the code: the frontmatter reader drops empty and comment lines of block text, and the fact would stand twice, once as sign and once as field.
- Every query language as shipped: the public repository names no product's language, and the gate could check the structure of none of them. A profile names what an organization reads.
- A stored mark "checked" or "tested" per block: a block that fails the structure check is never published, so the mark would say the same for every block, and nothing tests a rule on live data.
- A date as the start of the list form: a fire on the old prompt during the change would fail. The start is one prompt version constant in the gate.
- Rewriting the Detection paragraphs of older entries: no published entry is rewritten for its form, and an unchanged text keeps export ids stable.
- A warning for an indicator in code: an indicator in code reaches a blocklist as easily as one in prose, so the gate FAILs it and the verifier blocks on it.

## Reopen when

Known limits, each a reason to reopen when it costs more than it protects:

- **Service names.** The gate refuses every host-shaped name in a block, because no pattern tells a cloud provider's service name from an attacker's domain. A rule on cloud or cluster audit logs that must match a service name can therefore not be written as code: the item names the service in its sign. A dotted type or field name is refused for the same reason outside square brackets. Reopen when fires keep leaving such items as prose and an organization asks for them.
- **Names an attacker chose.** No pattern sees a file, pipe or service name an attacker picked, a payload without a link, or a check for an installed product. Only the verifier stands there.
- **Structure, not effect.** Nobody runs a rule.

Proposed at writing, no measure exists yet: audits find that verifier passes keep reporting blocks with a field, value or condition the cited page does not carry (the claim rows of kind `detection-code`, for example in more than one of ten entries with code over a month). Or a block with an indicator, exploit code or a payload reaches the site. Or an organization needs code outside the Detection part and brings the case.

## Links

CHANGELOG 4.171 · operator decision of 2026-12-28 (decisions D11 and D13 to D18 of the build) · amends [0001](0001-no-iocs.md) and [0008](0008-triage-ready-vendor-neutral-entries.md) · `prompts/cti-run.md` PD-3 and Phase 4 "The actionability contract" · `tools/word_budget.py` (`detection_items`) · `tools/check_run.py` (`detection-code`, `detection-items`) · `tools/claim_ledger.py` (claim kind `detection-code`) · `.claude/agents/cti-verification.md` checks 16 and 18 · `config/org-profile.yaml` (`detection`) · [docs/customization.md](../customization.md) "Say how you detect" · [0043](0043-every-part-of-an-entry-has-a-word-bound.md)
