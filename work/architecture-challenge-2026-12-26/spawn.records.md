# Lane `records`: drafts of decision records for the top findings

You write drafts only. Work in `/home/user/ctipilot`. An architecture challenge of this platform produced findings, and a cold review narrowed them. The operator will decide. Your drafts let the operator see each proposed decision in the form the repository uses.

## Read first

1. `CLAUDE.md` (what the repo is, the hard rules), `.claude/rules/decision-records.md`, `docs/adr/0000-template.md` and two accepted records as examples of tone and length: `docs/adr/0028-a-drop-names-its-precondition.md` and `docs/adr/0045-not-affected-needs-a-tested-rule-or-the-vendors-word.md`.
2. `work/architecture-challenge-2026-12-26/findings.ranked.md` (findings R1, R2, R7, R10, R11, R13) and the matching sections of `work/architecture-challenge-2026-12-26/lanes/cold.md` (the cold review's rulings). **The cold review's narrowed form is what you draft, not the lane's first proposal.**
3. The lane files for the numbers: `lanes/A.md`, `B.md`, `C.md` (R1), `E.md`, `F.md`, `K.md` (R2), `G.md` (R7), `H.md`, `B.md` (R10, R11), `I.md`, `F.md`, `J.md` (R13). Read only the sections you need.
4. Each existing record your draft touches, in full.

## Write these five drafts

Each goes to `work/architecture-challenge-2026-12-26/records/draft-<short-slug>.md`, in the exact form of the template, status `proposed`, date 2026-12-26, deciders "operator (pending), architecture challenge 2026-12-26". No number in the title (use `# NNNN. <title>`). Each names in its Links section the record it would supersede or amend, and says "supersedes" only where the old decision is reversed, otherwise "amends".

1. **For a flaw with reported exploitation, a guess about the organization's estate never decides a drop, and the drop check runs before writing.** From R1 as narrowed: keep (a) in its narrow form and (c). No PD-11 rewrite, no class list. Amends 0028, rests on 0030, limits the doubt sentence of PD-11 (so the operator must confirm). Alternatives rejected must include the PD-11 rewrite and the class list, with the cold review's reasons.
2. **The fix and workaround fields of the CVE record are kept and shown, and the CVE page lists the fix per entry.** From R2 as narrowed: the CVE page lists Fix and Affected per entry, `fetch_source.py cve-record` prints `solutions` and `workarounds`, the computed layer keeps the two fields. Corrects the reason given in 0045. The citation exception (the record as corroborating source for fix and workaround only) is NOT part of the decision. Name it under "Reopen when" and as an open operator question in Context.
3. **Every notification leaves a record.** From R7 as narrowed: `publish_run.py live` prints the text, the run record stores sent, withheld or failed, feed items carry the priority as a category, the sentences on hooks say what exists. Amends 0014. The correction change line and the webhook are operator questions, not part of the decision.
4. **The platform measures latency from timestamps and stores the audit's error count.** From R10 and R11 as narrowed: latency from the CVE record's timestamp with day-only values marked, the audit writes its count of wrong entries into a field. New record, related to 0023 and 0035. Say plainly that the 28.8 h figure cannot support the cadence question it was used for.
5. **`main` is protected as the documents say, or the documents say what is true.** From R13 as narrowed: the API shows only `deletion` and `non_fast_forward` on `main`, two docs claim direct pushes are refused. The decision as drafted: correct the two docs now. The protection rule itself is the operator's choice. Alternatives rejected must include the merge gate, with the cold review's trial (two platform releases fail the parent's gate), and holding tool changes (rejected in 0038). Amends 0003 and 0038.

## Rules

- Every number carries where it comes from (lane and file). Do not invent a number or a reason. A reason nobody wrote down is "not on record".
- Each draft is at most 45 lines. Plain short sentences, English, active voice, no em dashes, no semicolons.
- Write nothing under `docs/adr/`. Do not run `tools/adr.py new`. Edit no other file. Do not commit or push. Do not read `work/architecture-challenge-2026-12-26/ledger.md`.
- No indicators of compromise.

Keep each tool output small. Use narrow search terms and print only the few lines or the one section you need. Widen only if the first look misses.
When several tool calls do not depend on each other, make them in one message.

Return at most 8 lines: the five file names and, for each, the record it amends or supersedes.
