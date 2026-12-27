# Lane w3-e: the vulnerability stream, set E prompts

Read `work/platform-review-2026-12-27/spawn.common.md` first. Then `work/platform-review-2026-12-27/contracts.md`: the commander's amendments at its head, § 0, and § 6 (who does what in a fire), § 7 (commands), § 9 (records and texts, word for word). Read other sections only where yours point to them. The contract is the design. Where you find it wrong or impossible, do not redesign: build the nearest thing that keeps the interfaces of § 11 and say what you changed and why. The contract's line numbers predate Waves 1 and 2 (v4.164 and v4.165 are on the tree): match on the quoted text.

**Goal and why.** Operator decisions D1 and D17 (`decisions.md`) turn the CVE layer into one stream: every CVE record a row, two fixed rules, six sources, one page. Seven builders work from the same contract on disjoint files. You build set E prompts. The sets built before yours stand in the tree: read their returns in `lanes/w3-*.md` for deviations from the contract before you start.

**Build.** Every prompt and agent-definition text of § 9: the research domain S8 (S9 for overflow) in `prompts/cti-run.md` and `.claude/agents/cti-research.md`, the new `prompts/rule-admitted.md` (an entry-rule row is never triaged: the agent composes the entry and sets the priority by the same bars as every entry, and the verifier reads it like every entry), the changed standing order in `prompts/architecture-challenge.md` (no page and no prose for a CVE without a decision), `prompts/computed-advisory.md` where the tool no longer sets a priority, the audit's side in `prompts/quality-audit.md`. Decision D17 in one sentence where the rules are described: a family marked `lead` never makes an entry by rule. No prompt says that the stream finds everything (§ 10: 16 and 27 of the windows' entries with a CVE met neither rule). Use the exact commands from `lanes/w3-a.md`. Body text only: no banner, no `prompts/CHANGELOG.md`, and list for the CHANGELOG what each new rule replaces. Use the Edit tool for `.claude/agents/`. Then `python3 tools/test_prompt_commands.py` and `python3 tools/compose_prompts.py --check`. Give the size of `prompts/cti-run.md` in characters before and after.

**Scope.** Exactly the files § 11 lists for set E prompts. No other file. Keep every function name and shape of § 11's interfaces.

**Tests.** The row "Must be proved" of § 11 for your set, written first. Keys blanked. No test uses the network. On this machine put `SSL_CERT_FILE=/etc/ssl/cert.pem` in front of a command that reads the network.

**Skills.** `engineering:documentation` before you write.

**Output.** `lanes/w3-e.md`, return as the common brief says (up to 30 lines), with every deviation from the contract and every change another set needs.

## Added by the commander after sets B, C and D returned

- Operator decisions D17 and D19 (`decisions.md`, amendments 1 and 1a at the head of `contracts.md`): the list's marks are `entry` and `exploited`. Say it in one sentence where the prompts describe the rules: a product marked `exploited` makes an entry by rule only when it is exploited, a score alone makes a lead, and a record the vendor marks as needing no customer action never makes an entry by rule.
- From set D (`lanes/w3-d.md`): `prompts/research-missions.md` near line 7 still sends S1 to EUVD: the stream reads it now. The audit's G1 re-sweep loses the EUVD window and needs its replacement line in `prompts/quality-audit.md` (what the audit checks instead: the stream's rows and the due findings a fire carried). `prompts/check-run-fixes.md` needs rows for the check `rule-admissions` (unknown id FAILs, open due finding WARNs, with the exact messages from `lanes/w3-d.md`).
- From set B (`lanes/w3-b.md`): no prompt may say that the stream's exploitation marks are complete. EUVD's scores reach back 36 hours at most.

## Added by the commander after set A returned

Sets A, B, C and D are built and their tests pass. Read `lanes/w3-a.md` before you start: it lists the commands of `tools/vuln.py` as built, the keys of `work/<run-id>/cve-stream.json`, the rule names, the event `admitted`, the `GHSA-` ids and every deviation from `contracts.md`. Where the code and `contracts.md` differ, the code as built wins, and you say so in your lane report.
