# Lane w3-c: the vulnerability stream, set C rules

Read `work/platform-review-2026-12-27/spawn.common.md` first. Then `work/platform-review-2026-12-27/contracts.md`: the commander's amendments at its head, § 0, and § 4 (the two rules), § 5 (the list of well-known products, with the full first list), § 11 (interfaces and the test row for set C), and the commander's amendments at the head of the file (amendment 1 changes the entry rule: read it twice). Read other sections only where yours point to them. The contract is the design. Where you find it wrong or impossible, do not redesign: build the nearest thing that keeps the interfaces of § 11 and say what you changed and why.

**Goal and why.** Operator decision D1 (`decisions.md`) turns the CVE layer into one stream: every CVE record a row, two fixed rules, six sources. Seven builders work from the same contract on disjoint files. You build set C rules.

**Build.** The new `tools/vuln_known.py` with both rules as exact predicates, the new `config/well-known-products.yaml` with `admits: entry` or `admits: lead` per family (`browsers` is `lead`), its line in `config/fork-manifest.yaml`, and the priority taken out of the profile's advisories in `tools/vuln_rules.py`. The list is a platform file and names no real organization's systems. Apply the operator's test of decision D17 (`decisions.md`) to every other family and product: where products update themselves and ask nothing of the defender, propose `lead` in your return with the reason, and change nothing but `browsers` yourself.

**Scope.** Exactly the files § 11 lists for set C rules. No other file. The other sets are built at the same time or after you, against the interfaces of § 11, so keep every function name and shape of that section.

**Tests.** The row "Must be proved" of § 11 for your set, written first. Keys blanked. On this machine put `SSL_CERT_FILE=/etc/ssl/cert.pem` in front of a command that reads the network.

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` on a failing test.

**Output.** `lanes/w3-c.md`, return as the common brief says (up to 30 lines), with every deviation from the contract.
