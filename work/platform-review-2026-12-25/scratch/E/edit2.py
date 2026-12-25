"""Set E wave 1: content edits on the other prompt files and agent definitions (run once)."""
from pathlib import Path
R = Path("/home/user/ctipilot")
class F:
    def __init__(s, p): s.p = R/p; s.t = s.p.read_text()
    def rep(s, old, new, n=1):
        c = s.t.count(old); assert c == n, (s.p.name, c, old[:90]); s.t = s.t.replace(old, new)
    def between(s, a, b, new):
        assert s.t.count(a) == 1, (s.p.name, s.t.count(a), a[:80])
        i = s.t.index(a); j = s.t.index(b, i+len(a)); s.t = s.t[:i]+new+s.t[j:]
    def save(s): s.p.write_text(s.t)

# ---------- quality-audit.md ----------
q = F("prompts/quality-audit.md")
q.rep("(gate, verifier loop, publishing chain, quality gates, META)", "(gate, verifier loop, publishing chain, META)")
q.rep("- [ ] All shared gates from `prompts/cti-run.md` § Quality gates hold (gate exit 0, ≥1 verifier iteration, run record committed, publish verified).",
      "- [ ] The shared machinery of `prompts/cti-run.md` held: the full gate at exit 0 before the first verifier spawn and before commit, at least one verifier iteration (two for a CLEAN publish), the run record committed, `publish:` read from the actual poll.")
q.rep("and let the `## Correction — <at>` section state what was wrong, what is right, and the ground-truth source.",
      "and write the `## Correction — <at>` section with its ground-truth source, worded as § Updating an existing entry step 4 says.")
# truth-pass brief text, moved from cti-verification.md
q.rep("The brief carries the run id, the explicit entry-file list for the batch, its ledger path, the audit mandate (\"assume nothing, fetch ground truth\"), the batch's leads from the step 5b pre-pass and step 6a, and the output path.",
      "The brief carries the run id, the explicit entry-file list for the batch, its ledger path, the batch's leads from the step 5b pre-pass and step 6a, and the block under **Truth-pass brief** below, word for word: the verifier definition describes scope passes only, so a truth pass learns its contract from its brief.")
q.between("Return: one verdict row per ledger claim in `work/<run-id>/truth-T<batch>.claims.yaml`", "## Phase 2: Independent coverage re-sweeps",
"""**Truth-pass brief** (paste into every batch's brief, `T<batch>` filled in, with the list above):

> You are a retrospective truth pass, tag `truth-T<batch>`. Assume nothing, fetch ground truth. You have no scope file: your scope is every claim in `work/<run-id>/truth-T<batch>.ledger.yaml`, grouped under a `# entry:` line per entry.
>
> - **Stamps.** `truth-T<batch>.started_at` first and `truth-T<batch>.ended_at` last (`date -u +"%Y-%m-%dT%H:%M:%SZ" | tee …`) in place of the `verify.<tag>.*` stamps, progress in `truth-T<batch>.progress`.
> - **Reading.** Walk the ledger page by page: its closing `pages:` block names each cited page once, with the claims that rest on it, the cached body and the read mode. One grep call per page answers all its claims. Read a `fetch: fresh` page again with `--fresh`, and a page whole only where the grep leaves a claim open.
> - **Checks.** Each listed entry whole with your checks 1 to 11 and the IOC rule of check 18. On its `rating` claim also the priority bar of check 13 and the Admiralty rating against the sourcing present (F17).
> - **Output.** `truth-T<batch>.claims.yaml`: one verdict row per ledger claim, in the row shape of your § Return format. `truth-T<batch>.yaml`: a top-level `entries:` list with one row per listed entry, clean ones included, `{entry, verdict: clean|imprecision|factual-error, defect, ground_truth, ground_truth_url, passage}`, where `passage` is the verbatim ground-truth text the main agent re-reads before it acts. An entry with step 6a leads also carries `leads_6a:` rows `{finding, outcome: held|failed|new-defect, passage}`, one per lead.
> - **Close.** No `verify_close.py`. Your last call runs `python3 tools/claim_ledger.py <run-id> --truth-coverage T<batch>` and stamps `ended_at` only once it lists no claim without a row.

`run_record.py facts` counts the entry verdicts and the lead outcomes. The audit's headline number is `clean/total`.

""")
# item 14: deferrals and repeats
q.rep("and decide each open suggestion, older deferred ones included when their condition is met (`--status deferred`).",
      "and decide each open suggestion. Then run it with `--status deferred` and decide every deferral it marks as due (older than 14 days): adopted when the fix has shipped since or the condition is met, rejected when the premise is gone, deferred again only with a new named condition.")
q.rep("Targets several fires name are the strongest signal: weigh them first.",
      "Targets several fires name are the strongest signal: weigh them first. A suggestion that repeats is judged on the defect counts since the last decision, never on \"the rule already says so\": a rule that stands while its defect recurs is not working.")
# item 16: watch list
q.rep("Each fix ships under the prompt-editing rule and goes into the report's fixes table with the fire that showed it.",
      "Each fix ships under the prompt-editing rule and goes into the report's fixes table with the fire that showed it. **Watch until two audits have reported on them** the three effects the 2026-12-25 platform review aimed at: first-pass modality findings per fire (18 on 12-24, 10 on 12-25), the share of new entries with a Triage line (12% in December against 35 to 41% from August to November), and the first-pass truth-defect rate of the restating fields (summary 18%, title 15%, headline 14%, Detection line 21%, against 10% in the body). A number that has not moved means the rule did not work: replace it, never add a second one beside it.")
q.save()

# ---------- cti-verification.md ----------
v = F(".claude/agents/cti-verification.md")
v.between("**Audit fires.** Two differences, both stated in your brief.", "## What to read",
"""**Audit fires.** A retrospective truth pass gets its whole contract from its brief, with an entry list and a ledger instead of a scope file. In the audit's closing loop, a defect you find in text this fire did not change is labelled `(pre-existing)` at the start of its summary: advisory, except an F4 (a pre-existing fact no source supports).

""")
v.rep("the title, headline, summary, `immediate_action` and `actions[]` included. A flat \"allows\", \"lets\" or bare \"code execution\" is F3, also beside a report of exploitation, which does not say what the exploitation reached. On the 2026-12-10 fire no first pass flagged one and later passes found eight.",
      "the headline, summary, `immediate_action` and `actions[]` included. A flat \"allows\", \"lets\" or bare \"code execution\" is F3, also beside a report of exploitation, which does not say what the exploitation reached. A vulnerability's title names the weakness class (\"OS command injection\"): an effect in a title that no cited page states is F3, and the fix is the class, never a hedge.")
v.rep("Nor is a correction that names the statement it supersedes in the past tense (\"the 2026-12-01 update said the range was unconfirmed\") before the current fact (v4.142).",
      "Nor is a correction that names the statement it replaces once, in the past tense (\"4.2.2, not 4.3.0 as first published\").")
v.rep("(home-region or coverage-focus nexus, primary-sector targeting,", "(home-region or coverage-focus nexus, a supplier that serves the home region's public bodies whether or not a customer is named, primary-sector targeting,")
v.rep("an imminent shared threat) and should say which. One that clears none, or is framed around the victim's name rather than the lesson, is F7.",
      "an imminent shared threat), and the body names that ground in one clause: find the clause and test it. One without it, one that clears none, or one framed around the victim's name rather than the lesson, is F7.")
v.rep("`**Triage:**` (only with an honest discriminator) and `**Defender takeaway:**`", "`**Triage:**` (the benign-lookalike discriminator, where the cited facts hold one) and `**Defender takeaway:**`")
v.rep("A labelled line that restates the headline is F11.", "A labelled line that restates the headline is F11, and so is a takeaway that repeats an `actions[]` step.")
v.rep("An absent Triage line is never a defect.",
      "A missing Triage line is F8 when the entry's own cited facts hold the discriminator (quote it), and no finding when the sources support none. A Detection line that leans on \"unexpected\", \"unfamiliar\" or \"unusual\" without naming the baseline that makes it so is F8: the fix names the baseline from a cited fact or drops the word.")
v.save()

# ---------- cti-research.md ----------
r = F(".claude/agents/cti-research.md")
r.rep("    # One row per load-bearing claim (versions, scores, dates, counts, exploitation status,\n    # attribution, fix availability, scope words). `passage` is a literal substring of the\n    # cached body of `source_url`. The composer builds the entry's claim table from these.\n",
"""    # One row per load-bearing claim (versions, scores, dates, counts, exploitation status,
    # attribution, fix availability, scope words), and where the page has them, the four facts a
    # responder acts on: `detection` (log, telemetry or hunting guidance), `exposure` (the condition
    # and how to read it), `post-compromise-check` and `interim-mitigation` (with its limits).
    # The composer writes only what a row holds: 56 of 74 "missing responder fact" findings quoted
    # a passage no findings file carried. `passage` is a literal substring of the cached body of
    # `source_url`.
""")
r.rep("If a CVE id\nappears in plain text, expand to https://nvd.nist.gov/vuln/detail/<CVE>.\nIf the page", "Give a CVE id in\nplain text as the bare id, never as a link you built.\nIf the page")
r.rep("(c) is a confirmed incident, regulatory action or victim disclosure with a constituency nexus and a transferable lesson,",
      "(c) is a confirmed incident, regulatory action or victim disclosure with a constituency nexus and a transferable lesson (a supplier that serves the home region's public bodies has that nexus even when no customer is named yet),")
r.save()

# ---------- verification.md ----------
p = F("prompts/verification.md")
p.between("## Quality-gate checklist (agent self-check before the mechanical gate)", "## Operator review pattern", "")
p.save()

# ---------- check-run-fixes.md ----------
c = F("prompts/check-run-fixes.md")
c.rep("(a correction fixes the wrong text AND says what changed)", "(worded as `cti-run.md` § Updating an existing entry step 4 says)")
c.save()

# ---------- entry-template.md ----------
e = F("prompts/entry-template.md")
e.rep("""`python3 tools/entry_record.py add <entry-id> <type> --run-id "$RUN_ID" --fields <from diff> --summary-file F`
(`cti-run.md` Phase 4 § Updating an
existing entry, step 4): it stamps `at`, writes the `## <Type> — <at>`
section and moves `updated_at`, never by hand.""",
"""`python3 tools/entry_record.py add <entry-id> <type> --run-id "$RUN_ID" --fields <from diff> --section-file F`
(`cti-run.md` Phase 4 § Updating an
existing entry, step 4): it stamps `at`, writes the `## <Type> — <at>`
section, takes the record's `summary` from the section's first sentence
and moves `updated_at`, never by hand.""")
e.rep("""      The first fixed release is 4.2.2, as the vendor advisory's fix table names it, not 4.3.0
      as stated earlier. Readers who patched to 4.2.2 were already fixed.
""", """      The first fixed release is 4.2.2, as the vendor advisory's fix table names it, not 4.3.0
      as first published.
""")
e.rep("""The entry stated the first fixed release as 4.3.0. The vendor advisory's fix table names
4.2.2 ([Vendor PSIRT, YYYY-MM-DD](https://…)). Readers who patched to 4.2.2 on the original
guidance were already fixed. The misstatement affected only the version boundary.
""", """The first fixed release is 4.2.2, as the vendor advisory's fix table names it, not 4.3.0
as first published ([Vendor PSIRT, YYYY-MM-DD](https://…)). Systems already on 4.2.2 need
no further update.
""")
e.save()

# ---------- prompt-editing.md ----------
g = F(".claude/rules/prompt-editing.md")
g.rep("the edit itself, in the same commit.", "the edit itself, in the same commit. An edit that adds a rule names, in its CHANGELOG entry, the text it replaces, or says why nothing could go: every fire re-reads these files, and rules that only accumulate end up contradicting each other.")
g.save()
