# Lane w3-g: the vulnerability stream, set G docs

Read `work/platform-review-2026-12-27/spawn.common.md` first. Then `work/platform-review-2026-12-27/contracts.md`: the commander's amendments at its head, § 0, and § 9 (records and texts), § 0, § 4, § 5 and § 10 for the facts the documents state. Read other sections only where yours point to them. The contract is the design. Where you find it wrong or impossible, do not redesign: build the nearest thing that keeps the interfaces of § 11 and say what you changed and why. The contract's line numbers predate Waves 1 and 2 (v4.164 and v4.165 are on the tree): match on the quoted text.

**Goal and why.** Operator decisions D1 and D17 (`decisions.md`) turn the CVE layer into one stream: every CVE record a row, two fixed rules, six sources, one page. Seven builders work from the same contract on disjoint files. You build set G docs. The sets built before yours stand in the tree: read their returns in `lanes/w3-*.md` for deviations from the contract before you start.

**Build.** The documents of § 11 set G, and the decision records of § 9 through `python3 tools/adr.py new` (then `index` and `check`). The reason of each record is the operator's decision D1 of 2026-12-27 and, for the entry rule's reach, D17, quoted from `decisions.md`. Never invent a reason. The records say which parts are the commander's defaults (Q1, Q2, Q3, Q8, Q9, Q10 in `decisions.md`, and the amendments at the head of the contract), each with the alternative that was rejected and a reopen condition. An accepted older record is never rewritten: only its status line changes. `docs/vulnerability-layer.md` is rewritten to the stream as built (read `lanes/w3-a.md` to `lanes/w3-d.md` for what was built and where it differs from the contract). `docs/operator-patches.md`: a GitHub token for the advisory API as an optional item. Give the commander the exact new sentences for `CLAUDE.md` (the one path beside the gate, the commands table row for `tools/vuln.py`, the sentence in § What this repo is) in your return: you do not edit `CLAUDE.md`.

**Scope.** Exactly the files § 11 lists for set G docs. No other file. Keep every function name and shape of § 11's interfaces.

**Tests.** The row "Must be proved" of § 11 for your set, written first. Keys blanked. No test uses the network. On this machine put `SSL_CERT_FILE=/etc/ssl/cert.pem` in front of a command that reads the network.

**Skills.** `engineering:documentation` before you write. `engineering:architecture` for the records.

**Output.** `lanes/w3-g.md`, return as the common brief says (up to 30 lines), with every deviation from the contract and every change another set needs.
