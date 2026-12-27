# Lane w3-b: the vulnerability stream, set B sources

Read `work/platform-review-2026-12-27/spawn.common.md` first. Then `work/platform-review-2026-12-27/contracts.md`: the commander's amendments at its head, § 0, and § 3 (six sources, one row), § 1 (the row and the marks), § 11 (interfaces and the test row for set B). Read other sections only where yours point to them. The contract is the design. Where you find it wrong or impossible, do not redesign: build the nearest thing that keeps the interfaces of § 11 and say what you changed and why.

**Goal and why.** Operator decision D1 (`decisions.md`) turns the CVE layer into one stream: every CVE record a row, two fixed rules, six sources. Seven builders work from the same contract on disjoint files. You build set B sources.

**Build.** Three adapters in the new `tools/vuln_feeds.py` (ENISA's EUVD, Microsoft's update guide, the GitHub Advisory Database, reviewed advisories), one cursor each, and `poc` in `trim()`. Each raises `SourceError` on a bad answer and the stream goes on with the old cursor. No test uses the network: record one small real answer of each source as a fixture (public data, a generic client name, nothing about the operator), and cut it to a few records.

**Scope.** Exactly the files § 11 lists for set B sources. No other file. The other sets are built at the same time or after you, against the interfaces of § 11, so keep every function name and shape of that section.

**Tests.** The row "Must be proved" of § 11 for your set, written first. Keys blanked. On this machine put `SSL_CERT_FILE=/etc/ssl/cert.pem` in front of a command that reads the network.

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` on a failing test.

**Output.** `lanes/w3-b.md`, return as the common brief says (up to 30 lines), with every deviation from the contract.
