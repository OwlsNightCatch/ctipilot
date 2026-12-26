# Lane RP: prompts, agent definitions, session rules

Status: done. Read-only lane. Every file in scope was read in full, except two memory notes whose ends were cut on screen (`triage-ready-entries.md` footnotes, `ui-writing-style.md` body) and the CHANGELOG body.

## Counts

- Blocker: 0. Major: 8. Minor: 37 (with RP-45 and RP-46). Every "Old" text below was matched once, exactly, in its file at `004059c8`.
- `python3 tools/test_prompt_commands.py -v`: 7 of 7 passed, exit 0. Every quoted command parses.
- `python3 tools/compose_prompts.py --check`: the managed blocks of all four files are in sync.
- Every path the prompts, definitions and CLAUDE.md name exists, except files that are created on demand (`config/instance.yaml`, `state/threat_model.json`, `state/vuln/`) and two in `cleanup-coordinator.md` (RP-45).
- 20 of the minor findings are stories of past fires. Taking them out saves 1,281 bytes.

An edit to `prompts/` or `.claude/agents/` ships with the banner bump and the CHANGELOG entry in the same commit. Memory and hook edits do not.

## Major

### RP-01 · `prompts/cti-run.md`, line 330 (+471 bytes)

The only named way to the mandatory record is one tool. `cmd_init` (tools/run_record.py:710) calls `cadence.window(cadence.last_sweep())` for every intel run, also when `--window-hours` is given, so a traceback there leaves the fire without a record. Phase 1 also forbids the obvious way out ("Never copy a previous fire's record for its shape"). Every other single point of failure has a by-hand path (Phase 6, line 847, for `publish_run.py`). Read from the code, not seen as a failure: `cadence.py` tolerates a damaged record, so this is unlikely, but it is the worst outcome the rules name. A tool fix is as good: let `init` skip `cadence` when both hours are given.

Old:

````text
run `run_record.py init`, name the failed step and its error line in the notes, and publish the record through Phases 6 and 7 with what the fire could still do.
````

New:

````text
run `run_record.py init`, name the failed step and its error line in the notes, and publish the record through Phases 6 and 7 with what the fire could still do. If `init` itself ends in a traceback, write `runs/<RUN_DATE>/<RUN_ID>.md` by hand: copy the frontmatter keys of the newest record of the same kind, set `run_id`, `date`, `started`, the model keys, `prompt_version`, `window_hours` and `gap_hours` to this fire's values, every counter to 0, every list to `[]`, `sub_agents: {}`, `publish_status: pending`, and add the heading `## Verification & coverage notes`. This is the one case in which an older record is a template.
````

### RP-02 · `.claude/hooks/precompact.sh`, line 15 (+373 bytes)

`work/` is committed, so in a session that is no fire the hook names a finished fire. Seen in this review: the hook printed `2026-12-26T0355Z-intel`, which was published hours before. The summary then points an interactive session or a review agent at a run it must not touch. The comment promises "today", and nothing checks it. `.claude/settings.json` needs no change.

Old:

````text
# The newest fire this container started today (Phase 0 writes main.started_at).
RUN_ID=$(ls -t work/*/main.started_at 2>/dev/null | head -1 | cut -d/ -f2)
````

New:

````text
# The fire this container started today (Phase 0 writes main.started_at). A clone
# also carries the files of past fires, so only one git does not track yet counts,
# or one whose run record still says the publication is pending.
RUN_ID=""
for f in $(ls -t work/*/main.started_at 2>/dev/null | head -5); do
    id=$(echo "$f" | cut -d/ -f2)
    if ! git ls-files --error-unmatch "$f" >/dev/null 2>&1 \
       || grep -q '^publish_status: pending' "runs/${id%%T*}/${id}.md" 2>/dev/null; then
        RUN_ID=$id; break
    fi
done
````

### RP-03 · `.claude/memory/state-file-serialization.md`, line 7 (+346 bytes)

Contradiction. The note tells a session to edit both files by regex (its 2026-10-08 and 2026-11-03 paragraphs). `cti-run.md` lines 211 and 212 say "edit only through tools/state_edit.py".

Old:

````text
# State-file serialization — the procedure, not a constant
````

New:

````text
# State-file serialization — the procedure, not a constant

**Use `tools/state_edit.py` for `sources/sources.json` and `state/cves_seen.json`** (`cve`, `source`, `source-add`, `ledger`, `promote`, `check`). It edits inside the record and keeps the rest of the file byte for byte. The text edits below are what it does for you. They matter only when you change that tool, or a JSON file it does not cover.
````

### RP-04 · `.claude/memory/verification-lessons.md`, line 92 (+171 bytes)

False today for every new entry. `tools/word_budget.py` line 34 onward: main 100, 220 or 280 words by priority, the labelled lines have their own bounds, citations are dropped before counting. A composer who follows the note drops citations to save words.

Old:

````text
- **The 550-word `entry-shape` cap counts the whole body before the first changelog section, labelled lines included**, with link text only.
````

New:

````text
- **Entries first published before prompt v4.159 only. A newer entry has a bound per part (`tools/word_budget.py`, `cti-run.md` Phase 4), and a citation costs no words there.** The 550-word `entry-shape` cap counts the whole body before the first changelog section, labelled lines included, with link text only.
````

### RP-05 · `.claude/memory/verification-lessons.md`, line 150 (-158 bytes)

Same as RP-04, and the most harmful of the four places: it makes a citation look expensive. Delete it. `composition-traps-2026-11-25.md` keeps the old rule with its caveat.

Old:

````text
- **Every citation link counts toward the 550-word main-analysis bound (link text is counted).** Adding a citation adds about 3 words; trim in the same edit.
````

New: delete the text.

### RP-07 · `.claude/memory/entity-registry-graph.md`, line 15 (+27 bytes)

Contradicts CLAUDE.md § Hard rules: "registry keys are permanent", "a discovered duplicate is tombstoned". A deleted key breaks its permalink and the STIX id.

Old:

````text
Orphan duplicates (zero references) may be deleted outright, names folded into aliases; a referenced mistyped key
````

New:

````text
A duplicate nothing references gets the same tombstone, its names folded into the survivor's aliases. No key is ever deleted. A mistyped key
````

### RP-08 · `prompts/quality-audit.md`, line 237 (-166 bytes)

The section says in the present tense that waves run. The program is on hold (`cleanup-coordinator.md` line 3, ADR 0026, and the memory note of 2026-12-04, which also forbids proposing waves). An audit that reads only this file plans or recommends the wave.

Old:

````text
Both queues, and every other piece of old or unused material in the repository, are worked down by the one-time store cleanup program, `prompts/cleanup-coordinator.md`: cleanup waves, each a partial audit with a `partial` claim naming its wave, run in parallel on disjoint lanes and merged to `main` as each finishes, tracked in `docs/cleanup/STATUS.md`. The program ends by retiring this section.
````

New:

````text
The program that worked them down (`prompts/cleanup-coordinator.md`) is on hold by operator order of 2026-12-04: the legacy entries keep their label (`docs/adr/` 0026). Start no wave, take no batch, and propose neither in a report.
````

### RP-42 · `.claude/memory/design-system.md`, line 90 (-86 bytes)

The page was rebuilt with the short entries. A UI session that follows the note restores the old order.

Old:

````text
- **Body order is actionable-first:** immediate action, Defender actions,
  Analysis, Cited evidence, Updates, ATT&CK mapping, Sources, Revision
  history and provenance, every one an `.esec` with an `h2.esec-h` (count in
  `.esec-n`), so the page is a sequence of equal sections.
````

New:

````text
- **Body order:** `site/README.md` § output tree has it (title, last change,
  facts, Do now, What happened, then the rest). Every part is an `.esec` with
  an `h2.esec-h` (count in `.esec-n`).
````

## Minor

### RP-06 · `.claude/memory/verification-lessons.md`, line 108 (+62 bytes)

Third place of the old cap without its date.

Old:

````text
- **Every added fact on an over-limit entry must be paid for in the same edit** (the 550-word cap, and "no growth" on entries already over it)
````

New:

````text
- **Every added fact on an over-limit entry must be paid for in the same edit** (the 550-word cap of entries before v4.159, the bound of the part on later ones, and "no growth" on entries already over it)
````

### RP-09 · `prompts/quality-audit.md`, line 239 (-262 bytes)

History. The numbers live in ADR 0026.

Old:

````text
- **Legacy re-verification.** 478 entries were migrated from the v2 daily briefs before claim verification and inline citations existed, and the trailing windows never reach them: when the 2026-09-30 audit finally looked, it found a state attribution the cited authority never made, victims moved to the wrong exploitation wave, five CVEs marked exploited where the vendor reported one, and statistics absent from the cited report. Take
````

New:

````text
- **Legacy re-verification.** 478 entries came from the old daily briefs before claims were verified (`python3 tools/legacy_review.py --stats` prints how many are left). Take
````

### RP-10 · `prompts/quality-audit.md`, line 182 (-141 bytes)

History, and "notification channel" misleads: `high` never notifies (CLAUDE.md § Operator notification policy).

Old:

````text
Institutionalizes recommendation 3 of the 2026-07-11 audit: *"the `high` share (37 %) is stable but on the generous side. One pass a month over the priority distribution against F-category drift keeps the notification channel honest."*
````

New:

````text
One pass a month over the priority distribution keeps the `high` and `critical` grades honest.
````

### RP-11 · `prompts/cti-run.md`, line 691 (+0 bytes)

The colon announces a block that comes one paragraph later.

Old:

````text
which checks every row and writes nothing on a gap:

Print the shape with
````

New:

````text
which checks every row and writes nothing on a gap.

Print the shape with
````

### RP-12 · `prompts/cti-run.md`, line 784 (+73 bytes)

"Wrote a record" reads as changelog, run or threat model record. Both quiet fires of 2026-12-02 ran the loop with 2 and 3 passes, so the rule is right and only the words are unclear.

Old:

````text
A fire that wrote a record and no entry still runs this loop.
````

New:

````text
A fire with no new and no updated entry still runs this loop: the claims are then its run record's notes and its threat model records.
````

### RP-13 · `prompts/cti-run.md`, line 259 (+26 bytes)

A conflict leaves the clone in a half-merged state, the next `git switch -c` then refuses, and the fire writes into conflicted files. Rare, since a fresh clone fast-forwards.

Old:

````text
   git fetch origin main && git merge --no-edit -q origin/main
````

New:

````text
   git fetch origin main && { git merge --no-edit -q origin/main || git merge --abort; }
````

### RP-14 · `prompts/cti-run.md`, line 218 (+127 bytes)

The list omits seven tools the prompt calls by name.

Old:

````text
Tools this prompt drives (each has `--help`): `run_summary.py` (state digest),
````

New:

````text
Tools this prompt drives (each has `--help`): `threat_model.py`, `wait_agents.py`, `findings_digest.py`, `publish_run.py`, `retro.py`, `attack_data.py`, `sync_products.py`, `run_summary.py` (state digest),
````

### RP-15 · `prompts/cti-run.md`, line 212 (+464 bytes)

The repo map lacks four stores the fire writes and one prompt file.

Old:

````text
state/source_health.json           # source reachability snapshot (tools/source_health.py)
````

New:

````text
state/source_health.json           # source reachability snapshot (tools/source_health.py)
state/coverage_backlog.md          # items an earlier fire could not publish (Phase 0 step 6)
state/cve_stream.json              # CVE leads and their disposition (tools/vuln.py stream)
threat-model/                      # threat model records; edit only through tools/threat_model.py
retros/YYYY-MM-DD/<run-id>.md      # retrospective (exactly one per fire)
prompts/research-missions.md       # each domain's questions (plan_sweep.py copies them into the slices)
````

### RP-16 · `prompts/cti-run.md`, line 907 (+114 bytes)

The currency list of a self-edit misses the documents of the newer layers, so they drift.

Old:

````text
`docs/operating.md`, `prompts/verification.md`,
````

New:

````text
`docs/operating.md`, `docs/vulnerability-layer.md`, `docs/customization.md`, `threat-model/README.md`, `prompts/research-missions.md`, `prompts/verification.md`,
````

### RP-17 · `prompts/entry-template.md`, line 98 (+93 bytes)

`docs/pipeline.md` line 202 has the key. Without it `quote-literal` guesses the page from the publisher name and falls back to every source (tools/check_run.py:2980).

Old:

````text
  - quote: "verbatim exploitation-status quote from a fetched page"
    publisher: "Vendor PSIRT"
````

New:

````text
  - quote: "verbatim exploitation-status quote from a fetched page"
    publisher: "Vendor PSIRT"
    source_url: "https://vendor.example/psirt/advisory-id"   # the page that holds the words
````

### RP-19 · `prompts/research-missions.md`, line 11 (-67 bytes)

Story.

Old:

````text
is S4's alone (on 2026-12-19 both agents drilled the same three stories from it): leave
````

New:

````text
is S4's alone: leave
````

### RP-20 · `.claude/agents/cti-research.md`, line 47 (-87 bytes)

Story. The rule and its reason stand before it.

Old:

````text
 (2026-12-20: one audit pass's verdict rows landed in two other passes' files that way)
````

New: delete the text.

### RP-21 · `.claude/agents/cti-research.md`, line 49 (-81 bytes)

Story.

Old:

````text
 On 2026-12-05 S1 compacted mid-sweep and rebuilt its ledger from the transcript.
````

New: delete the text.

### RP-22 · `.claude/agents/cti-research.md`, line 69 (-83 bytes)

Story with counts that age.

Old:

````text
The main agent decides it, because nine critical or high entries since 2026-11-27 were first dropped, mostly for a missing exploitation signal, and five of them now record exploitation.
````

New:

````text
The main agent decides it, because a missing exploitation signal is the usual reason for a wrong drop.
````

### RP-23 · `.claude/agents/cti-research.md`, line 73 (-86 bytes)

Story.

Old:

````text
 (the 20:49Z S1 read a pre-auth telnetd disclosure and returned with no verdict on it)
````

New: delete the text.

### RP-24 · `.claude/agents/cti-research.md`, line 101 (-39 bytes)

Story.

Old:

````text
, as lab52 and Sophos did on 2026-12-03)
````

New:

````text
)
````

### RP-25 · `.claude/agents/cti-research.md`, line 118 (-67 bytes)

Story out. In its place the rule that the retrospective of 2026-12-26 asks for (R3, authentik: three sibling advisories missed, found in iteration 6).

Old:

````text
 (on 2026-12-22 a Proxmox thread posted eleven advisories, a PAM flaw that hands out an authentication ticket for any enabled user among them, and only the two with CVE ids reached triage). A forum
````

New:

````text
. The same holds for a release that fixes several flaws: read its whole advisory list before you state a count or a scope. A forum
````

### RP-26 · `.claude/agents/cti-research.md`, line 122 (-122 bytes)

Story.

Old:

````text
On the 2026-12-02 16:11Z fire the four researchers made 63 to 120 calls each, three in four with a single tool, and their last calls re-read 230 K to 320 K tokens each. Reads that
````

New:

````text
Late calls re-read 230 K to 320 K tokens each. Reads that
````

### RP-27 · `.claude/agents/cti-research.md`, line 122 (-34 bytes)

Story.

Old:

````text
Three habits cost the 20:49Z S1 about 40 of its 91 calls: (a) re-reading a record the slice marks
````

New:

````text
Six habits waste calls: (a) re-reading a record the slice marks
````

### RP-28 · `.claude/agents/cti-research.md`, line 122 (-65 bytes)

Story.

Old:

````text
Three more cost the 20:49Z S2 to S4 about 40 of their 149 calls: (d) closing by hand
````

New:

````text
(d) Closing by hand
````

### RP-29 · `.claude/agents/cti-research.md`, line 156 (-80 bytes)

Story shortened. The ratio is the reason for the rule.

Old:

````text
mostly returns older material (the 2026-12-02 13:25Z S1 note), and from 2026-11-01 to 12-02, 2,626 queries surfaced 17 items first (S2 and S4 ran 27 to 28 per spawn). So the
````

New:

````text
mostly returns older material: of 2,626 queries in a month, 17 surfaced an item first. So the
````

### RP-30 · `.claude/agents/cti-research.md`, line 362 (-196 bytes)

Story.

Old:

````text
 On 2026-11-25 the GT13 item carried two of the six CVEs GreyNoise named, so a domain-controller RCE and a Linux kernel remote root used against government targets never reached their own entries.
````

New: delete the text.

### RP-31 · `prompts/cti-run.md`, line 226 (-20 bytes)

Story.

Old:

````text
 whose dedup passes everything (2026-08-24, twice).
````

New:

````text
 whose dedup passes everything.
````

### RP-32 · `prompts/cti-run.md`, line 456 (-100 bytes)

Story.

Old:

````text
 (a past run fabricated "S1 returned: …" text with invented CVE ids before any agent had returned)
````

New: delete the text.

### RP-33 · `prompts/cti-run.md`, line 470 (-43 bytes)

Story.

Old:

````text
, and attribution and paraphrase drift were 263 of 1,150 verifier findings in one month. The remedy
````

New:

````text
, mostly as attribution and paraphrase drift. The remedy
````

### RP-34 · `prompts/cti-run.md`, line 782 (-159 bytes)

Story.

Old:

````text
 reads that page's own change log or revision history first: the one fix in 41 that did not hold after the final pass (2026-11-24 to 12-02, `docs/measurements/2026-12-02-post-verifier-fixes.md`) named the wrong version.
````

New:

````text
 reads that page's own change log or revision history first.
````

### RP-35 · `prompts/cti-run.md`, line 261 (-20 bytes)

Story.

Old:

````text
   # that starts on main switches before the first write (2026-12-02 11:35Z).
````

New:

````text
   # that starts on main switches before the first write.
````

### RP-36 · `.claude/memory/setup-review-2026-09-29.md`, line 16 (+12 bytes)

CLAUDE.md and cti-run Phase 4: a line without support is left out.

Old:

````text
every entry closes with `**Exposure:**`, `**Detection:**`, `**Triage:**` (honest only), `**Defender takeaway:**`;
````

New:

````text
an entry closes with those of `**Exposure:**`, `**Detection:**`, `**Triage:**`, `**Defender takeaway:**` its sources support;
````

### RP-37 · `.claude/memory/csaf-msrc-transcription.md`, line 14 (+4 bytes)

The recipe exists (subcommand `cve-record`) and prints the containers read here.

Old:

````text
- **CVE record** (`url https://cveawg.mitre.org/api/cve/<id>`):
````

New:

````text
- **CVE record** (`python3 tools/fetch_source.py cve-record <id>`):
````

### RP-38 · `.claude/memory/decision-2026-12-04-sonnet-compaction.md`, line 9 (+88 bytes)

The file holds four keys today (Sonnet and Opus, 5-5 and 5-6), and the newest December records name the 5-6 generation. The note names one.

Old:

````text
**Decision:** `.claude/settings.json` `modelSettings.claude-sonnet-5-5.autoCompactWindow: 400000`, alongside the Opus key from 2026-12-02.
````

New:

````text
**Decision:** `.claude/settings.json` `modelSettings.<model>.autoCompactWindow: 400000` for each Sonnet and Opus generation in use. A new generation needs its own key: check the newest run record's `model_id` against the keys.
````

### RP-39 · `.claude/memory/entry-lifecycle-v4.md`, line 21 (+12 bytes)

The tool does it since the close-out moved into `publish_run.py`.

Old:

````text
— stage with `git add -u entries/` or Phase 6 ships the record without the entry.
````

New:

````text
— `publish_run.py push` stages it (`git add -u entries/`). A commit by hand must do the same.
````

### RP-40 · `prompts/check-run-fixes.md`, line 67 (+173 bytes)

30 labels of `check_run.py` have no recipe. Their messages carry the fix. A cold reader who greps the file needs to know that silence is meant.

Old:

````text
Frequent WARN recipes:
````

New:

````text
A label without a recipe here (`run-integrity`, `run-facts`, `campaign-cves`, `advisory-cves`, `field-tokens`, `source-date` and others) prints its own fix in the message.

Frequent WARN recipes:
````

### RP-43 · `.claude/memory/design-system.md`, line 108 (-137 bytes)

`with_provenance` no longer exists in `site/build.py`. `.emeta__stamps` in line 73 of the same note is gone too.

Old:

````text
- **Pipeline internals stay out of the reading flow.** `render_update_block`
  takes `with_provenance`; the permalink passes False, so the run link and the
  raw changed-field names appear only in the Revision-history panel. Day pages
  and feeds keep them (no history panel there).
````

New:

````text
- **Pipeline internals stay out of the reading flow.** The run link and the
  raw changed-field names appear only in the entry's History section.
````

### RP-44 · `.claude/memory/verification-lessons.md`, line 124 (+25 bytes)

Fourth place of the old cap without its date.

Old:

````text
- **The gate counts words on link text and warns only when a record grew an analysis past 550.**
````

New:

````text
- **On entries before v4.159 the gate counts words on link text and warns only when a record grew an analysis past 550.**
````

### RP-41 · `prompts/platform-review.md`, line 99 (+48 bytes)

False today: "Nothing tells a fire which technologies the organization does not run". Followed as written, the next review designs a second mechanism.

Old:

````text
Today the only relevance levers are the prose in `config/org-profile.yaml` (`organization`, `region_focus`, `description`) and an empty `watchlist`. Nothing tells a fire which technologies the organization does not run or does not care about. So the fires spend research, verification and reader attention on items no analyst here acts on.

Brief an `opus` lane (L9) to design and, after your decision, build a scoping mechanism. It answers:
````

New:

````text
The mechanism is built: `scope_exclusions` in `config/org-profile.yaml`, `tools/scope_rules.py` and `cti-run.md` PD-11 § Scope marks (`docs/adr/` 0029 and 0030). The public profile ships it empty.

Brief an `opus` lane (L9) to test it: replay the last two weeks with a filled fixture (`python3 tools/scope_rules.py replay --help`), count what a sample rule set removes, and name every critical or high item it would drop wrongly. The questions below are the yardstick, not a design order:
````

### RP-45 · `prompts/cleanup-coordinator.md`, whole file (needs the operator's word)

Nothing runs it. It is on hold since 2026-12-04, and ADR 0026 decided that the legacy entries stay labelled with no repair waves. It is also out of date: line 168 names `tools/migrate_briefs.py` and `tools/migrate_updates.py`, which are gone, line 95 points to "the Saturday/Sunday rule above", which has no such name, and release tags stand in its rules (lines 38, 43, 44, 132).

Recommendation: retire it, since the operator asked that nothing unused stays. Git keeps the history. The set to remove or edit in one commit:

- Delete `prompts/cleanup-coordinator.md` (21.7 KB), `docs/cleanup/STATUS.md` (28.1 KB), `work/cleanup/` (about 1 MB), and the memory notes `operator-directive-2026-10-20-cleanup-program.md` and `operator-directive-2026-10-21-parallel-waves.md` with their index line.
- Edit what points there: `README.md`, `docs/routines.md`, `docs/architecture.md`, `docs/operating.md`, `docs/pipeline.md`, `config/fork-manifest.yaml`, `tools/merge_state.py` (lines 47 to 98, with its test), `prompts/quality-audit.md` (line 95, the sentences on waves, and RP-08), `.claude/memory/operator-directive-2026-12-04-legacy-and-watchlist.md`.
- Keep `tools/legacy_review.py` and `state/legacy_review.json`: the label on the site and the audit's `--unaudited` queue need them.

- Two remote branches of the program are left for the operator to delete: `cleanup/2026-10-18-carry-forward` and `cleanup/2026-10-21-wave-04-wip`.

If the operator wants to keep the program on hold, apply RP-08 only.

### RP-46 · `prompts/cti-run.md`, line 843: one paragraph of 3,397 characters

It holds four exit codes, three meanings of exit 1, the staged paths and five "never" rules. A fire reads it at its largest context, and an exit code decides whether the record ships. Replacement with the same rules (no rule dropped):

````text
Give the call `timeout: 600000`: it builds the site beside the gate, which alone takes about two minutes. It runs `retro.py check`, the full gate and the site build, then stages, commits, merges `origin/main`, re-runs the gate when the merge pulled new work, and pushes. Read its exit code:

| Exit | Meaning | Do |
|---|---|---|
| 0 | pushed | Phase 7 |
| 1, nothing committed | a gate FAIL, a missing or unanswered retrospective, or a `run-clock` FAIL (`completed` before an iteration or sub-agent `ended_at`) | Fix and re-run. A corrected duration past 24 h is explained in the notes, never trimmed. |
| 1, a key value in the staged diff | `push` prints the variable and the file | Take the value out of the file, never re-run with it in place, say so in the notes. |
| 1, after the merge | the merged store fails the gate, usually because a concurrent fire published the same finding (guard #9). The commit and the merge stay local | Fold or reference the duplicate, re-dedup the conflict, re-run `push`, which commits the fix. |
| 3 | committed, not pushed | Re-run `push`. |
| 4 | a WARN or a failed site build, nothing committed | Fix every warning this fire caused and re-run (`run-facts`: run `run_record.py fill`). Fix a build failure whose cause is in this fire's own files. |

**`--accept-warnings`** passes a warning the fire cannot fix (its own telemetry facts, named in the notes) and a build failure this fire's files did not cause (named in the notes and the retrospective), because a missing run record is the worst outcome. It never passes a gate FAIL. Each re-run spends up to 420 seconds on the build, so use the flag at once when the build shows such a traceback or the call has timed out twice.

**What it stages:** `git add -u entries/` for every updated entry in its own date folder, the day's `entries/`, `runs/` and `retros/` folders, `entities/registry.yaml`, `state/cves_seen.json`, `state/cve_stream.json`, `state/source_health.json`, `state/coverage_backlog.md`, `state/threat_model.json` (only the audit writes it), `threat-model/`, `sources/sources.json`, `.claude/memory/` and the whole `work/<run-id>/`, the operator's forensic surface, plus anything you staged before it. Never `git add -A`. A tool or prompt file this fire changed is staged with `git add <path>` before `push` (`push` names any it left out), and the run record's notes name each such file.

**The commit message** is built from disk (new entries by kind, updated ids, deep dive, critical count, changelog records, entities, source changes, CVE counts, verification state). `--message-file F` replaces it.

**The merge:** `tools/merge_state.py` resolves conflicts in the state files. What it cannot prove sound aborts the merge, the branch is pushed as it is, and the workflow fails loud.

**Always:** never `git push origin HEAD:main`, never `--force`, never roll back the local commit on a push failure. Every later push goes through `push` too, which waits while the remote branch still holds the earlier push.
````

Other paragraphs over 2,000 characters that hide rules the same way, to split into lists without new words when next edited: `cti-run.md` 786, `quality-audit.md` 149, 153 and 168, `cti-research.md` 67, 69, 109 and 110 (4,693 characters, the recipe list).

## Is each prompt file used and current

| File | Read by | Verdict |
|---|---|---|
| `cti-run.md` | the intel routine, the audit, `prompt_section.py` | current |
| `quality-audit.md` | the audit routine | current except RP-08 to RP-10 |
| `check-run-fixes.md` | `cti-run.md` Phase 5.5 | current. 30 gate labels have no recipe, their messages carry the fix (RP-40) |
| `entry-template.md` | `cti-run.md` Phase 4, `cti-research.md`, `check_run.py` names it | current except RP-17 |
| `research-missions.md` | `tools/plan_sweep.py` copies it into the slices | current |
| `verification.md` | `cti-run.md` PD-5 and PD-6, `docs/pipeline.md`, holds one composed block | current |
| `platform-review.md` | a person, on demand | § 7 is false today (RP-41) |
| `cleanup-coordinator.md` | nobody since 2026-12-04 | retire (RP-45) |

## Memory notes

All 43 notes are in the index, no link is broken, and one index line is over its bound of 170 characters (`MEMORY.md` line 19, 183).

| Verdict | Notes |
|---|---|
| Contradicts a rule or the code | `state-file-serialization` (RP-03), `verification-lessons` (RP-04 to RP-06, RP-44), `entity-registry-graph` (RP-07), `design-system` (RP-42, RP-43), `csaf-msrc-transcription`, `decision-2026-12-04-sonnet-compaction`, `entry-lifecycle-v4`, `setup-review-2026-09-29` (RP-36 to RP-39) |
| Mostly history | `site-landing-live-brief`: the bullets "Feed head", "Timeline rows" and "Phone pass" name `.feedhead-tools`, `.tl-item`, `.tl-meta` and `.tl-body`, and none of them is in `site/` any more. Delete these three bullets. The note says itself that they are history |
| Unused if RP-45 ships | the two cleanup directives |
| True and used | the rest |

`verification-lessons.md` is 28 KB, the largest note. It loads only on demand, so its cost is small, but four of its lines went stale the day the word bounds changed (2026-12-25). A change of a bound should search the notes for the old number.

## Sound

- The reading plan in parts, and every section reference between the prompts, the definitions and the docs, resolves.
- Verifier roles, exit rules and the cap agree between `cti-run.md` Phase 5.7, `cti-verification.md` and the audit.
- The CVE stream fails soft at every step: a failed call or a missing file is one line in the notes. Its field names (`store.seen_in`, `store.says_exploited`, `carried_from`, `also_kev_window`) match `tools/vuln_stream.py`.
- `publish_run.py` does what Phase 6 says of its exit codes and flags, and a by-hand path stands beside it.
- A quiet fire works: both fires of December without any entry ran the verifier loop and published.
- A blocked spawn, a stalled agent and a dead reader pool each have a bounded way out.
- PD-11's bar is worded shorter in `cti-research.md`, but the rule "one class is never dropped" covers what it leaves out.
- The hooks always exit 0. Fetched text is treated as data in all three agent texts.

## What a world-class pipeline prompt would have, and this lacks

1. **One table for broken tools**: tool, what still works, by-hand path, line for the notes. Today each path stands in its own phase, and I found none for `run_record.py init`, `run_record.py fill` and `claim_ledger.py`. About +1,500 bytes in `cti-run.md`, some of it moved.
2. **One page of phases**: phase, command, artefact on disk, exit condition. It is what an agent needs after a compaction, and the retrospective of 2026-12-25 counts 9 re-reads of the prompt. About +1,200 bytes.
3. **One list of drop reasons for every candidate**, whether it came from the stream, KEV or an agent. Today stream leads have codes (`stream-drop <reason>`) and other drops are prose in the notes, so the visible triage history of a CVE needs two parsers. About +700 bytes, and a tool change.
4. **A check of each applied fix before the next pass**: a finding recorded as applied whose text is not in the file (retrospective of 2026-12-26, iteration 2). A line in the ledger tool, about +150 bytes in the prompt.
5. **Sibling flaws of one release**: the rule in RP-25, plus the release's advisory list in the verifier's pages block (three shards asked for it on 2026-12-26). About +150 bytes.
