# Lane w3-a: the vulnerability stream, set A core

Read `work/platform-review-2026-12-27/spawn.common.md` first. Then `work/platform-review-2026-12-27/contracts.md`: the commander's amendments at its head, § 0, and § 1 (the row), § 2 (the files), § 6 (who does what in a fire: the slice, `due`, the bounds, the carry), § 7 (commands), § 10 (the replay command), § 11. Read other sections only where yours point to them. The contract is the design. Where you find it wrong or impossible, do not redesign: build the nearest thing that keeps the interfaces of § 11 and say what you changed and why. The contract's line numbers predate Waves 1 and 2 (v4.164 and v4.165 are on the tree): match on the quoted text.

**Goal and why.** Operator decisions D1 and D17 (`decisions.md`) turn the CVE layer into one stream: every CVE record a row, two fixed rules, six sources, one page. Seven builders work from the same contract on disjoint files. You build set A core. The sets built before yours stand in the tree: read their returns in `lanes/w3-*.md` for deviations from the contract before you start.

**Build.** The row, the status computed from row, history and entries, the day and month files under `state/cves/`, and the commands `stream`, `due`, `status`, `seed`, `replay`, `stream-close` with the research agent's slice. Sets B (source adapters in `tools/vuln_feeds.py`) and C (rules in `tools/vuln_known.py`, list in `config/well-known-products.yaml`) are built: call their functions, never copy them. The tool sets no priority anywhere: no output has the key `priority`. Do not run `seed` into the repository: the commander runs it in the release commit. Prove `replay --days 30` on your code in a scratch copy and give the findings a day and the new ones a day for both windows of § 10 (expected with browsers as leads: about 2.67 and 2.43, new 1.20 and 1.00). The replay downloads public CVE data by git (about 285 MB into the ignored cache): that is allowed.

**Scope.** Exactly the files § 11 lists for set A core. No other file. Keep every function name and shape of § 11's interfaces.

**Tests.** The row "Must be proved" of § 11 for your set, written first. Keys blanked. No test uses the network. On this machine put `SSL_CERT_FILE=/etc/ssl/cert.pem` in front of a command that reads the network.

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` on a failing test.

**Output.** `lanes/w3-a.md`, return as the common brief says (up to 30 lines), with every deviation from the contract and every change another set needs.

## Added by the commander after set C returned (`lanes/w3-c.md`)

- **Grouping is decided:** due findings are grouped by vendor and product family and day (one vendor's release for one family makes one entry), not by single product. Windows 10 and Windows Server of one Patch Tuesday are one finding, macOS and iOS of one Apple release are one finding. The brief's rule is "rows of one vendor advisory make one entry, not one per CVE". Where an advisory id is known for the rows (a Microsoft release, a vendor bulletin id), rows of one advisory group together first. The replay of set C gives with this grouping 2.50 and 2.37 findings a day, 1.10 and 1.03 of them new. Your `replay` must land within 10 percent of that.
- Set C removed `priority()` from `tools/vuln_rules.py`. In `tools/vuln.py` drop `"priority"` from the required keys in `kept_advisories` and `a['priority']` from the print of `advisories`. Until then every stored advisory file counts as damaged, is recomputed and loses its `advisory-wait` notes: check with a test that an advisory file written before this change keeps its notes. Fix the two priority tests in `tools/test_vuln.py` (125 of 127 pass now).
- Call `vuln_known.load_list()` in `vuln.py check`. It raises `ValueError` naming every problem.
- Ask `Known.match` for every affected product in `build`. In `group`, use the product's own name when the matched term is `*`.
- Both rules of set C take an optional `products=` list, because a row does not hold the `admits` mark. `ENTRY_RULE_ON = False` gives leads named `known-product`.
- Set B (`tools/vuln_feeds.py`) may still be in work when you start. Build against the interface of § 11 and read `lanes/w3-b.md` when it appears.
