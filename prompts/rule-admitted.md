# Composing a due finding of the vulnerability stream

Read this only when `due[]` in `work/<run-id>/cve-stream.json` holds a finding (`prompts/cti-run.md` Phase 0 step 8). It belongs to Phase 4 and takes its rules from there.

A rule of `config/vulnerability-rules.yaml` with the action `entry` has decided that each due finding gets an entry. **You compose it, you do not triage it.** Never judge its relevance or leave it out. Everything else in Phase 4 applies: the claim table, citations, word budget, rating, ATT&CK.

**Compose now, enrich later.** The rule is there for speed: it publishes that there is something before the full story is known. Write what the public records and the vendor's advisory support today, short if that is all there is, and never hold the entry back for more detail. Only a finding without any page to cite waits (item 7). A later fire adds what comes up as an `update` on the same entry.

**The rule.** Each finding names it (`rule`), and `python3 tools/vuln.py rules` prints what it asks for in plain words. Never edit the rules or the product groups in a fire: they are the operator's.

Work the findings of `due[]` without a disposition, in the order of the file. Those in `due_carried[]` wait for the next fire.

1. **Where it goes.** `covered_by` names the entries that hold a CVE of the finding.

   | Case | What you do |
   |---|---|
   | No entry | A new entry |
   | An entry covers the flaw but lacks a CVE | An `update` that adds it, `internal: true` when a reader learns nothing |
   | An entry has every CVE and does not say that the flaw is exploited, also when the finding's `why` says that it was due before | An `update` that says it, with `exploited` in the CVE's `status` and a change line of kind `exploited` |
   | Entries have every CVE and say all of it | No record. Say `covered` (item 7) |

   One release of a vendor is one entry: when several due findings belong to it, the block holds all their ids. Never write two entries for one flaw. `cves[]` names every CVE of the finding.
2. **The block**, copied from the file. On an existing entry the changelog record that covers the finding adds it (`--fields` names `rule_admission`). The gate FAILs an id that the file does not have, so no other entry ever gets one. **When the block already has the id** (a flaw that was due before), leave the block and do not name it in `--fields`: `exploited` in the CVE's `status` closes the finding.

   ```yaml
   rule_admission:
     ids: ["due-1a2b3c4d"]
     rule: "exploited-in-a-well-known-product"   # the finding's `rule`. Of several findings, that of an exploited one
     family: "network-edge"                      # the finding's `family`, or null
     computed_at: "2026-12-28T03:57Z"
   ```

3. **You set the priority**, by the same bars as for every entry. The rule says that an entry exists, never how urgent it is. `routine` is a valid answer, `critical` needs the critical bar. A score alone raises nothing.
4. **Length.** Below `high` two or three sentences are enough: what an attacker gains, what the attack needs, the fixed version. The rows of a new entry carry their structured versions all the same (`affected_ranges`, `fixed_versions`, `ranges_complete` from the cited advisory, or `[]`, `[]` and `false`), and each of its products without a summary gets one in Phase 5. A Detection part stays optional here, and when you write one it is the list of Phase 4 (`- <Class>: <sign>`), with code only where the cited pages support it.
5. **The row is a pointer, no source.** The score, the affected and the fixed version and the word on exploitation each need a page you cite. Whose score it is stands in the row. When the vendor's page gives another one, write the vendor's and cite it. When the vendor's page prints no CVE id, the id stands in `cves[]` and the text names the advisory by the vendor's own id: the CVE record is cited for a fixed version or a workaround only, never for the id.
6. **Only the vendor's page exists:** `verification: single-source`, `sourcing_note: "The vendor's advisory is the only source found."`
7. **No entry in this fire** has three reasons and no fourth. No word for "not relevant" exists:

   ```bash
   python3 tools/vuln.py due "$RUN_ID" due-1a2b3c4d covered "<the entry that says it all>"
   python3 tools/vuln.py due "$RUN_ID" due-1a2b3c4d wait "<what was tried>"
   python3 tools/vuln.py due "$RUN_ID" due-1a2b3c4d mismatch "<the product the record is about>"
   ```

   - `covered`: an entry says it all. The tool refuses it while a CVE of the finding stands in no entry's `cves[]`, and while an exploited one does not have `exploited` in its `status` there. The line it prints says what to write.
   - `wait`: no page can be cited (a CVE record page alone does not count), or S8 returned nothing on it. It comes back in the next fire. One with `wait.tried` waited before: look elsewhere than that note says, then compose it or say `wait` again. Name the earlier tries in the new note, because the tool keeps the last one only. From its third fire on (`wait.at` is the first day) it also gets a `Coverage gaps:` line with its id and what was tried.
   - `mismatch`: the record is not about the product that the rule means. The finding becomes a lead of this fire, which you judge like any other. This is a fact about the product, never about relevance.

After the entries are written, `stream-close` (Phase 5) links each finding to its entry by the ids in the block and names each one that is still open. An entry settles a finding only when every CVE of it stands in `cves[]`. A finding with the disposition `rule-no-longer-met` needs nothing from you: the public record changed and the tool closed it.
