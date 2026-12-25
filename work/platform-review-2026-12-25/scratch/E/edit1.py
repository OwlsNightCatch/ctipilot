"""Set E wave 1: content edits on prompts/cti-run.md (run once)."""
from pathlib import Path
import re
P = Path("/home/user/ctipilot/prompts/cti-run.md")
t = P.read_text()
def rep(old, new, n=1):
    global t
    c = t.count(old)
    assert c == n, (c, old[:90])
    t = t.replace(old, new)
def between(a, b, new):
    """Replace from the start of a (inclusive) to the start of b (exclusive)."""
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    i = t.index(a); j = t.index(b, i + len(a))
    t = t[:i] + new + t[j:]

# --- low-risk cuts (L4 rows 5, 6, 8, 12, 13, 14, 15 without :302) ---
between("2. **The coverage brief, `work/${RUN_ID}/prior_coverage_brief.md`", "3. **`Read work/${RUN_ID}/state-brief.md`**",
"""2. **The coverage brief, `work/${RUN_ID}/prior_coverage_brief.md`: read it once, in full, at the start of Phase 2, not now.** It is the dedup view: one line per entry of the last 14 days by activity (earlier runs today included), then the 30-day deep-dive history and the recent fires' `borderline-drop:` lines (re-check a drop made on thin evidence, never re-drop by reflex). For any candidate, `python3 tools/coverage_lookup.py check "$RUN_ID" CVE-… "<actor or product>" <url> …` prints the full matching records, store-wide for CVEs and URLs. "NO MATCH" is the signal.

""")
between("    It allocates every active and candidate `sources.json` record to one domain", "11. Initialise the `TodoWrite` plan.",
"""    It writes the agents' input (`slice.S1.md` to `slice.S4.md`, `probe.json`): every source record allocated to one domain (S1 active threats and vulns, S2 home region and sector, S3 research, S4 incidents), every feed read once, quiet sources dropped, unseen items listed, the revision watch at the end of S1, the home press sweep and the victim pages at the end of S4. Read the printed plan (one line per domain, one for the watch), never the slice files. A failed sweep the plan names is one `Coverage gaps:` line, a missed essential source an `Essential-coverage:` line. The docstring of `tools/plan_sweep.py` says how it allocates and probes.

""")
between("Fix every `FAIL` and re-run until exit 0. The script is read-only", "**Zero-warning discipline.** A WARN is a defect",
"""Fix every `FAIL` and re-run until exit 0 (`prompts/check-run-fixes.md` has recipes). `--fast` is for fix loops, the full gate runs before the first spawn, after every fix round that changed an entry, and before commit. Drop `--pre-verify` once iteration 1 is recorded, and never hand-write a verification block to satisfy the gate. The console shows what needs action, `work/<run-id>/gate.log` holds every line: `grep` it, never redirect into it.

""")
between("What the gate checks is normative in [`docs/pipeline.md`]", "\n\n---\n\n## Phase 5.7:",
"""What the gate checks: [`docs/pipeline.md`](../docs/pipeline.md) § The mechanical gate. **A `check-crashed` FAIL is a defect in the tool**: fix the tool or the value it choked on when you can. Otherwise record the traceback line and proceed, it is the one FAIL that never blocks the run record.""")
between("| Role | When | Scope | Page reads |", "**Numbers no cited page holds",
"""| Role | When | Scope the tool writes |
|---|---|---|
| `first` | iteration 1 | every claim |
| `post-fix` | after a NEEDS_FIXES | changed claims, the claims around them, the previous pass's defect classes, a sample of the rest |
| `confirmation` | after a CLEAN | every claim, cold |
| `fix-check` | after an early exit's fixes (rule 5) | changed claims and the fields that restate them |

The tool decides the scope, the page reads (cached or fresh) and the shard count (about 40 claims a shard, at most eight, an entry never split): run every brief it names, all shards of a pass in one message, and never narrow or re-shard by hand. Together the shards are one iteration. **A pass that left in-scope claims unanswered is incomplete and its CLEAN never counts** (it returned without the close, or `ingest` exits 1): `touch` its brief and spawn a fresh verifier on that same brief as the same iteration. It keeps the rows on disk and answers the rest. A second incomplete pass of one iteration is a stall (§ Hard rules).

""")
between("**Numbers no cited page holds", "**Defect classes travel, findings do not.**",
"""**Two advisory lists print before the spawn.** `numbers not on the cited page`: cite each number to the page that states it, or cut it. `hedges a restating field drops`: carry the source's hedge into the title, headline, summary, action or registry summary. A sentence that states a different fact, or a page that writes the number another way, needs no change. The whole lists are `work/<run-id>/unplaced.iter<N>.txt` and `hedges.iter<N>.txt`.

""")
between("`claim_ledger.py --role` also writes the brief,", "**A blocked spawn** (the content classifier",
"""`claim_ledger.py --role` also writes each brief, `work/<run-id>/spawn.verify.iter<N>[.sK].md`. So the order is fixed: write `remediation.iter<N-1>.txt` (it fills `## Deltas`), run the gate (its page-check lines go in the brief), then the ledger. Add what the tool cannot know with `--notes-file work/<run-id>/notes.iter<N>.md`, written in the same Bash call: a page whose metadata carries no date with the date its text shows, and one `verify_in_this_iteration` line per delta that needs a specific check. Never read the brief back or copy an earlier one. Spawn with a three-line message per shard, all in one message, and wait with `wait_agents.py <run-id> verify.iter<N>[.sK] …` (guard #10).

""")
between("It re-counts the run record (`run_record.py fill`", "**Retrospective (MANDATORY",
"""It closes the record from disk (counters, clock, facts line, candidate promotions, `bodies.tsv`, revision snapshot, token use) and prints the whole retrospective template with a filled suggestion example: run it unpiped and answer from that output. State nothing about the fire's counts, ids or backlog that the facts line contradicts.

""")
between("## Quality gates (self-check before the final turn)", "## Output\n", "")

# --- 18: supplier incidents (PD-11 c) ---
rep("a shared target profile, an actor that plausibly also targets it) and a transferable lesson;",
    "a shared target profile, an actor that plausibly also targets it) and a transferable lesson. An incident at a supplier that serves public-sector bodies in the home region counts as touching the constituency even when no customer is named yet;")

# --- 16: sourcing_note ---
rep("2. **PD-5**: assign `verification` and `sourcing_note`. The note is at most two plain sentences and 90 words of provenance: who reports the finding, which record owns the id or score, the carve-out in plain words (a single first-hand source, a vendor speaking for its own product) or the disagreement. Never the method, the retrieval, another entry of the store or what the body already says (the gate warns, `reader-text-internals`).",
    "2. **PD-5**: assign `verification`. A single-source entry or a carve-out carries a `sourcing_note` that names the situation in plain words (a single first-hand source, a vendor speaking for its own product). On a multi-source entry the note is `null` unless the sources disagree or the owner of an id or score needs naming. It is at most two plain sentences and 90 words, never the method, the retrieval, another entry of the store or what the body already says (the gate warns, `reader-text-internals`).")

# --- 15: titles ---
rep("the CVE or name, vendor and product, the flaw or event, and CVSS for a vulnerability. Fixed versions,",
    "the CVE or name, vendor and product, the flaw or event, and CVSS for a vulnerability. A vulnerability's title names the weakness class, \"OS command injection\", never an effect the source does not state, \"lets an attacker run code\". Fixed versions,")
rep("is written \"may let\" or \"could let\" in the title, headline, summary, immediate action and `actions[]` as in the body, never \"allows\", \"lets\" or a bare \"unauthenticated code execution\".",
    "is written \"may let\" or \"could let\" in the headline, summary, immediate action and `actions[]` as in the body, never \"allows\", \"lets\" or a bare \"unauthenticated code execution\". A title avoids the question by naming the weakness class.")
rep(" On the 2026-12-10 fire the first pass flagged none of these, and passes three, four and five found eight on three entries in turn, over the title, headline, summary, immediate action and body.", "")

# --- 1: Triage line and baselines ---
rep("a sentence saying there is nothing to hunt is no Detection line (v4.130: the 2026-12-12 Bedag entry put one into the hunt backlog).",
    "a sentence saying there is nothing to hunt is no Detection line. A line that leans on \"unexpected\", \"unfamiliar\" or \"unusual\" names the baseline that makes it so (the accounts, paths or parent processes that are normal there), or drops the word: a triage agent cannot evaluate \"unexpected\" alone.")
rep("3. **`**Triage:**`** only where the cited mechanism gives an honest benign-lookalike discriminator (§ Triage-ready behavioral description).",
    "3. **`**Triage:**`** whenever the entry's own cited facts hold a benign-lookalike discriminator, so look for one before you leave the line out, and never fold it into Detection. Omitted where the sources support none (§ Triage-ready behavioral description).")

# --- 2: takeaway and immediate_action ---
rep("(out-of-band patch, interim mitigation, hunt, block, or no change unless a stated condition holds), the scope condition, any post-remediation step. Never a restated headline, and it opens",
    "(out-of-band patch, interim mitigation, hunt, block, or no change unless a stated condition holds) and its scope condition. Where `actions[]` is not empty it adds only what the actions lack (what the patch does not fix, when no change is needed). Never a restated headline, and it opens")
rep("`immediate_action` is what the notification hooks page on-call with: a false critical trains the reader to ignore the channel.",
    "`immediate_action` is what the notification hooks page on-call with: at most two sentences and 60 words, the situation and the first step with its fixed version or update name. The other builds and the follow-up check stay in `actions[]`. A false critical trains the reader to ignore the channel.")

# --- 3: incident floor ---
rep("it is `routine` and at most two sentences plus its transfer ground, or it is dropped.",
    "it is `routine` and at most two sentences plus its transfer ground, or it is dropped. Its summary is at most 50 words, the body does not repeat it, and its takeaway speaks to the defenders of peer organizations (what to ask the provider, which connection to check), not to the victim's customers.")

# --- 4: actions ---
rep("(\"enable MFA\", \"patch regularly\", \"monitor for suspicious activity\"), it never appears, even dressed in product names.",
    "(\"enable MFA\", \"patch regularly\", \"monitor for suspicious activity\"), it never appears, even dressed in product names. An authority's general advice to all organizations belongs in the takeaway, however urgent its wording.")

# --- 6 and 17: record wording and summary ---
rep(" A statement that was wrong when written is corrected where it stands, and this fire's section then states the current fact without quoting the old wording, which the entry no longer carries. On 2026-12-20 the audit rewrote three earlier sections to a later reading and also wrote corrections quoting what those sections had said, so each correction described text the entry no longer held, and a later pass had to restore the sections.",
    " A statement that was wrong when written is corrected where it stands. On 2026-12-20 the audit rewrote three earlier sections to a later reading, and a later pass had to restore them.")
between("4. **Write the record with the tool.**", "   It brings a pre-changelog entry to the current keys first",
"""4. **Write the record with the tool.** `python3 tools/entry_record.py diff <entry-id> --run-id "$RUN_ID"` prints the fields you changed (`fields` must name them all, `body` included). For a reader-facing change, write the section body (only the inline-cited delta, never a recap, never pipeline internals such as field names) to `work/<run-id>/records/<entry-id>.section.md`. The record's `summary`, which the timeline row and the feed item show, is that section's first sentence: open the section with one that stands alone, and `add` takes it from there. An internal record has no section, so write its summary to `<entry-id>.summary.txt`.

   **Record wording, sections and summaries alike:** state the current fact about the world, a correction may name the statement it replaces once and in the past tense ("the first fixed release is 4.2.2, not 4.3.0 as first published"), and never narrate the edit ("the entry now says", "was trimmed"). So a statement the source no longer supports becomes a current fact ("Unit 42's revised post no longer reports connection pressure"), and a sentence cut for length or repetition is declared through `fields` alone. The one exception is the internal length-only trim of step 2, whose summary no reader sees and names what was cut.

   ```bash
   python3 tools/entry_record.py add <entry-id> <update|correction|improvement> --run-id "$RUN_ID" \\
       --fields <from diff> [--section-file work/<run-id>/records/<entry-id>.section.md | \\
       --internal --summary-file work/<run-id>/records/<entry-id>.summary.txt]
   ```

""")
rep(" A correction may name the statement it supersedes, in the past tense (\"the 2026-12-01 update said the range was unconfirmed\"), then states the current fact, never what the edit did (\"it now gives\", v4.142).",
    " How a changelog record words its change: § Updating an existing entry step 4.")

# --- 13: self-evolution against § Style and output discipline ---
rep("The agent has full authority to modify this prompt, the source list, documentation, sub-agent structure, tooling, and repo layout when doing so improves future runs. Changes commit alongside the run for after-the-fact review. The repo is the agent's durable memory.",
    "The agent has full authority to modify this prompt, the source list, documentation, sub-agent structure, tooling, and repo layout. An intel fire uses it where the fire itself needed the change (§ Style and output discipline) and for the `UNSOLVED` source repairs of Phase 5, and leaves every other improvement to the quality audit as a retrospective suggestion. Changes commit alongside the run for after-the-fact review. The repo is the agent's durable memory.")
rep("### Encouraged self-edits\n\nSource-list curation,", "### What a self-edit may cover\n\nSource-list curation,")
rep("An improvement you noticed but did not need is one line in the run record for the next audit.",
    "An improvement you noticed but did not need is a retrospective suggestion for the next audit.")
P.write_text(t)
print(len(t))
