# Lane w3-f: the vulnerability stream, set F site

Read `work/platform-review-2026-12-27/spawn.common.md` first. Then `work/platform-review-2026-12-27/contracts.md`: the commander's amendments at its head, § 0, and § 8 (the site: data files, parts, filters, addresses, which CVEs keep a page), § 1 (the row), § 11. Read other sections only where yours point to them. The contract is the design. Where you find it wrong or impossible, do not redesign: build the nearest thing that keeps the interfaces of § 11 and say what you changed and why. The contract's line numbers predate Waves 1 and 2 (v4.164 and v4.165 are on the tree): match on the quoted text.

**Goal and why.** Operator decisions D1 and D17 (`decisions.md`) turn the CVE layer into one stream: every CVE record a row, two fixed rules, six sources, one page. Seven builders work from the same contract on disjoint files. You build set F site. The sets built before yours stand in the tree: read their returns in `lanes/w3-*.md` for deviations from the contract before you start.

**Build.** One page `/vulnerabilities/` in place of `/cves/` and `/stream/`, with redirects from both old addresses, one line that says what it is, the first row on the first phone screen, filters by status, exploitation, score and time that work from the address, opening on the rows with a decision in the last days and loading the rest in parts (every part under 4 MiB). A page of its own only for a CVE with an entry, a lead or a decision. A row names whose score it is. The page prints both rules and the list of well-known products with the mark `entry` or `lead` per family, from `tools/vuln_known.py` and the config file, never from a copy. Every place that names the two old pages changes (`work/platform-review-2026-12-27/review/vuln.md` § 7 and `review/site.md` § 8 list them: menu, footer, sitemap, llms.txt, exports, links in entry pages). A full redesign of the site follows in the next wave: build this page cleanly from the site's present components and do not restyle other pages. No site-identity literal in `site/build.py`, the pages stay static, the security policy is not loosened. Build against a fixture of rows written with `vuln_rows.write`. `python3 site/build.py` prints no warning: give the size line (394.9 MiB before). Extend `site/browser_check.js` as § 11 says. A browser does not start in this sandbox: the commander runs the check.

**Scope.** Exactly the files § 11 lists for set F site. No other file. Keep every function name and shape of § 11's interfaces.

**Tests.** The row "Must be proved" of § 11 for your set, written first. Keys blanked. No test uses the network. On this machine put `SSL_CERT_FILE=/etc/ssl/cert.pem` in front of a command that reads the network.

**Skills.** `engineering:testing-strategy` before you write tests. `frontend-design:frontend-design` and `design:ux-copy` for the page. `engineering:debug` on a failing test.

**Output.** `lanes/w3-f.md`, return as the common brief says (up to 30 lines), with every deviation from the contract and every change another set needs.

## Added by the commander after sets B, C and D returned

- Operator decisions D17 and D19 (`decisions.md`, amendments 1 and 1a at the head of `contracts.md`): the list's marks are `entry` and `exploited`, settable on one product inside a family, plus a list of vendor-run services that never match. The page prints the two rules from `vuln_known.LEAD_TEXT` and `ENTRY_TEXT`, and the list with each mark in plain words ("entry at 9.0 or exploited", "entry only when exploited"), behind a closed block, not above the rows.
- From set D (`lanes/w3-d.md`): an entry admitted by rule carries the block `rule_admission` in its frontmatter (`site/content_model.py` `RULE_ADMISSION_KEYS`). The entry page shows one line for it (which rule admitted it), in the place where the page shows how a finding was found.
- A row may carry `no_action` (the vendor says no customer action is required) and `ghsa` ids. Show `no_action` as a plain word in the row's facts, and a GitHub advisory without a CVE by its `GHSA` id.

## Added by the commander after set A returned

Sets A, B, C and D are built and their tests pass. Read `lanes/w3-a.md` before you start: it lists the commands of `tools/vuln.py` as built, the keys of `work/<run-id>/cve-stream.json`, the rule names, the event `admitted`, the `GHSA-` ids and every deviation from `contracts.md`. Where the code and `contracts.md` differ, the code as built wins, and you say so in your lane report.
- From set A: `site/cve_stream.py` and `site/data_keys.json` still read `unknown_vendors`, which is gone. The stream's rows now live in `state/cves/<year>/<day>.jsonl` (read through `tools/vuln_rows.py`). The repository's rows are seeded by the commander after you return (`python3 tools/vuln.py seed --days 30`), so build and test against a seed you make in a scratch copy, and keep the build passing on a repository with no row file at all (an instance starts empty).
