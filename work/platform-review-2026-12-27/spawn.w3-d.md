# Lane w3-d: the vulnerability stream, set D pipeline

Read `work/platform-review-2026-12-27/spawn.common.md` first. Then `work/platform-review-2026-12-27/contracts.md`: the commander's amendments at its head, § 0, and § 2 (the files and the state merge), § 6 (the fire: staging, S1 without the EUVD window, the gate, the block `rule_admission`), § 11. Read other sections only where yours point to them. The contract is the design. Where you find it wrong or impossible, do not redesign: build the nearest thing that keeps the interfaces of § 11 and say what you changed and why. The contract's line numbers predate Waves 1 and 2 (v4.164 and v4.165 are on the tree): match on the quoted text.

**Goal and why.** Operator decisions D1 and D17 (`decisions.md`) turn the CVE layer into one stream: every CVE record a row, two fixed rules, six sources, one page. Seven builders work from the same contract on disjoint files. You build set D pipeline. The sets built before yours stand in the tree: read their returns in `lanes/w3-*.md` for deviations from the contract before you start.

**Build.** The merge of row files in `tools/merge_state.py` (version 1 against version 2 of the stream file included), staging of new day files in `tools/publish_run.py`, S1's slice without the EUVD window in `tools/plan_sweep.py`, the gate in `tools/check_run.py` (unknown id FAILs, open due finding WARNs, `rule_advisory` entries of the store pass unchanged), `findings_close.py`, `run_record.py`, `coverage_lookup.py`, and `RULE_ADMISSION_KEYS` with `rule_admission_problems` in `site/content_model.py`. The test for `tools/fork_sync.py` (`init` removes every row). Sets A, B and C stand in the tree or are being finished: build against § 11's interfaces.

**Scope.** Exactly the files § 11 lists for set D pipeline. No other file. Keep every function name and shape of § 11's interfaces.

**Tests.** The row "Must be proved" of § 11 for your set, written first. Keys blanked. No test uses the network. On this machine put `SSL_CERT_FILE=/etc/ssl/cert.pem` in front of a command that reads the network.

**Skills.** `engineering:testing-strategy` before you write tests. `engineering:debug` on a failing test.

**Output.** `lanes/w3-d.md`, return as the common brief says (up to 30 lines), with every deviation from the contract and every change another set needs.
