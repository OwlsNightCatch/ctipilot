# Set Q: the audit's scope (F11, F29, F52, F55)

Files changed: `tools/claim_ledger.py`, `tools/legacy_review.py`, `tools/run_summary.py` (the `--unconfirmed-since` part only), their three test files, `state/legacy_review.json` (96 rows added). Replay scripts: `scratch/Q2/` (`replay.py <audit-run-id>`, `unread.py`, `unaud2.py`).

## Two facts that differ from the approved proposal

1. **"100 entries no audit has read" is not right.** 100 high and critical entries of July to September carry no audit *changelog record*. The audits' own artifacts under `work/*-audit/truth-*.yaml` show:

   | State | Entries |
   |---|---|
   | No audit verdict of any kind | 16 (all high) |
   | One verdict for the entry as a whole, 2026-07-18 to 2026-09-27, before the claim ledger existed | 80 |
   | Already read claim by claim by a later audit | 4 |

   L3 stated this limit ("a clean read leaves none"). The queue is still worth it: 14 of the 25 source misreads corrected since 11-27 sit on entries filed before October (L3), and most entries of that time had passed the older check. The queue holds 96 entries, 3,044 claims, and starts with the critical ones, then the 16.

2. **The saving is about 4 USD an audit, not 11 to 13.** The estimate counted 847 claims before the approved exceptions. With them, 309 are left on 12-20.

## Design

### Settled claims (F52)

A truth pass does not read a claim when all of these hold:
- an audit and at least one other fire read it `ok`, and no reading since the older of the two said anything else
- it has the same text (the claim id is a hash of it) and cites the same pages. An unlinked claim (a record summary) rests on the page its last reader named
- each page is in this audit's cache, is no living advisory, and has the text one of those readers read

Always read: every claim of a critical entry, title, headline, summary, immediate action, actions, labelled lines, the rating, and the `cves[]` rows. I added the last two. A `cves[]` row holds facts from several pages, so no single page can vouch for it, and 2 of the 27 rows the rule first left out on 12-20 were defects.

A row whose passage is empty, a note in parentheses or one passage on more than 7 rows is no reading (the 2026-12-13 passes TB and TE wrote such rows by script).

**Same page.** `bodies.tsv` hashes the whole cached file, and the head of an extract carries `fetched: "<day>"`. So the hash differs between days on an unchanged page: 41 of 562 shared pages matched by hash between the 12-13 and 12-20 audits, 253 more had the same length. The rule takes an equal hash or an equal length. A request below adds a hash without that line.

**Sample.** One in ten of the settled claims (at least one a batch, seeded by run id and batch) stays in the ledger as `why: settled-sample`. `--truth-coverage` prints its defects for the batch, `--settled-rate` over all audits.

Rejected:
- Treating a page whose length moved by 2% or less as unchanged. On 12-20 it would leave out 106 more claims with no defect among them, but the operator was told that claims on changed pages are always read.
- A YAML load of past rows. It took 50 seconds a batch. A pattern reader takes about 4 for all six batches and gave the same verdict on all 7,987 rows of 60 sampled files.

### Fixes no pass read (F55)

`--unconfirmed-since` listed the last pass's findings. It did not say which text the fixes left. `claim_ledger.unread_fixes` computes that: the claims an entry has now, minus those at the fire's `base.sha`, minus those any pass of that fire or a later one gave a verdict row. A re-pointed citation counts as unread. Each claim is listed once, under the newest fire that made it.

It is wired into two places. `--unconfirmed-since` prints the list per fire. `--truth` marks the same claims `why: unread-fix`, so the pass sees them in its own ledger and nobody copies a list. No extra batch is needed: an entry a fire touched is in the audit's window anyway.

### The queue (F11)

Rows live in `state/legacy_review.json` with status `unaudited`. The merge rule there already lets `reviewed` win. The site's "not re-verified" label and the legacy count read `pending` only, so they do not change. A sibling file would have needed changes in `merge_state.py` and the docs for the same result.

Order: critical first, then entries without any audit verdict, then by use (newer entries that reference the entry or share a CVE or entity key with it). The brief named priority and use. I put "no verdict" between them because those 16 are the ones the operator meant.

`--done` marks only entries whose every claim has a verdict row in that run's truth passes, so a batch cannot be closed unread. An entry an audit reads for another reason leaves the queue by itself. The window is fixed (2026-07-01 to 2026-09-30), so a fork with its own store starts with an empty queue.

## Measured effect

Replay on past ledgers, read only, history cut off at the audit's own run id:

| | 12-13 | 12-20 |
|---|---|---|
| Claims in the truth ledgers | 1,832 | 3,636 |
| Settled | 56 | 309 |
| Read anyway (sample) | about 6 | about 31 |
| Reads saved | about 50 | about 278 |
| Truth cost a claim | 0.0176 USD | 0.0152 USD |
| Saving | about 1 USD | about 4 USD |
| Defects among the settled | 0 | 2 (0.6%) |
| Defect rate of all other claims | 2.4% | 4.6% |

- The two missed on 12-20: the EUVD score clause of CVE-2026-52910 (F3), and the "injection" wording for CVE-2026-141123 in the NetScaler entry (F3). Each has a one in ten chance of being sampled.
- 12-13 is low because audits before 12-06 committed no `bodies.tsv`: 356 of its 413 "page changed" claims had no page row to compare. 12-20 is the better guide.
- 12-20, claims kept and their defects: always read 577 (46), critical entry 548 (37), labelled line 487 (9), not read ok twice 1,114 (49), page changed 406 (8), page living or uncached 170 (4), citation changed 25 (1).
- Queue cost: the first 15 entries hold 454 claims, about 7 USD at the 12-20 rate. 96 entries at 15 a week are 7 audits. **The skip pays for about half of it**, so an audit costs about 3 USD more than before, not the same.
- Unread text found now: 40 claims on 22 entries from the 12-20 audit (L3 counted 33 fixes on 22 entries by hand). Also 1, 2 and 5 claims from the intel fires of 12-22, 12-23 and 12-24. The first two ended on a CLEAN fix-check, which the old list left out: text changed after the last pass, or was not in its scope.

Tests: `test_claim_ledger.py` 50/50 (5 new), `test_legacy_review.py` 3/3 (1 new), `test_run_summary.py` 15/15 (1 new), `test_prompt_commands.py` 6/6, `merge_state.py --selftest` passed. Not run: `check_run.py --all` (other sets were mid-edit), and a truth ledger over a live page cache (the past caches are not committed, so the settled path ran in the unit test and the replay only).

## Command lines and output

```
python3 tools/claim_ledger.py "$RUN_ID" --truth TA <entry file>...
  truth ledger TA: 20 entries, 1307 claims, …
    settled: N read ok by an audit and another fire on the same text and page, N left out, N sampled -> truth-TA.settled.yaml
    kept: not read ok twice 330, critical entry 167, …
    29 marked `why: unread-fix`: written after a fire's last verifier pass, read by nobody
python3 tools/claim_ledger.py "$RUN_ID" --truth-coverage TA      # adds: settled sample: 4/4 read, 0 defect(s)
python3 tools/claim_ledger.py "$RUN_ID" --settled-rate
python3 tools/legacy_review.py --unaudited --next 15             # entries/<id>.md  # <priority>, <n> newer entries build on it, <last audit verdict>
python3 tools/legacy_review.py --unaudited --done "$RUN_ID"      # every queue entry this run's truth passes answered in full
python3 tools/legacy_review.py --unaudited --stats
```

## Requests

### P: `prompts/quality-audit.md`

1. **§ Session budget item 2** (line 39). Replace "**At most ten research spawns per fire**, retries, continuations and follow-up research included: at most six truth passes (Phase 1), the three re-sweeps G1–G3 with one spawn each (Phase 2) and at most one follow-up research spawn. The Phase 5.7 verifier shards are bounded by the claims they read (item 3), not by a spawn count." with:
   > **At most twenty research and truth spawns per fire**, retries, continuations and follow-up research included: up to six truth passes over the window and one over the queue of step 6b (Phase 1), the three re-sweeps G1 to G3 with one spawn each (Phase 2), and follow-up research. The Phase 5.7 verifier passes are outside this limit: their cap is 8 iterations and the claim budget of item 3.
2. **§ Session budget item 6** (line 43). Append: "The queue of step 6b is primary work (operator decision 2026-12-25)."
3. **Phase 0 step 6** (line 100). Replace "an updated entry is re-verified as a whole, the new section included" with "an updated entry is re-verified as a whole, the new section included, except the settled claims its ledger leaves out (Phase 1)". "At most six" batches there stays: it is the window's share.
4. **Phase 0 step 6a** (line 101). Replace the sentence "A fire whose rule-5 fixes a CLEAN fix-check pass re-read is not listed: its fixes were read the same day." with:
   > Under each fire it also names every claim the fire changed that no pass has read since, and it lists a fire that ended on a CLEAN fix-check only when such claims are left. The truth ledger marks the same claims `why: unread-fix`.

   And replace "Each finding with an applied fix goes to the truth pass that owns the entry as a named lead" with "Each finding with an applied fix, and each unread claim, goes to the truth pass that owns the entry as a named lead".
5. **Phase 0 step 6b** (line 102). Replace the whole step with:
   > 6b. **Entries no audit has read claim by claim.** One extra truth pass takes the next batch of high and critical July to September entries, `python3 tools/legacy_review.py --unaudited --next 15`. After the pass, `python3 tools/legacy_review.py --unaudited --done "$RUN_ID"` marks what it answered in full, and the report gives the count left. The legacy queue stays in § Secondary work.
6. **Phase 1, paragraph "Batches are named"** (line 110). Replace "(the whole-entry ledger the audits from 2026-10-18 built with a script each copied from the last one's work directory)" with:
   > The ledger leaves out a claim that an audit and another fire read ok on the same text and page, keeps a sample of one in ten, and lists what it left out in `truth-T<batch>.settled.yaml`. Critical entries, titles, headlines, summaries, actions, labelled lines, ratings and `cves[]` rows are always in it.
7. **Truth-pass brief, "Checks"** (line 123 or near). Replace "Each listed entry whole with your checks 1 to 11" with "Every claim of the ledger with your checks 1 to 11. A claim an entry carries that the ledger does not list was settled by earlier passes: do not read it. Read the claims marked `why: unread-fix` first and report each as a `leads_6a` row".
8. **Phase 3 item 1** (line 149) or the report template. Add: "Report `python3 tools/claim_ledger.py "$RUN_ID" --settled-rate`. When the sample's rate over the last audits reaches the rate of the other claims, the skip is wrong: name it as a finding."
9. **Quality gates.** Line 245: "at most 20 spawns are logged in `budget.tsv`" becomes "at most 20 research and truth spawns are logged in `budget.tsv` (verifier shards are logged and not counted)". Line 263: "budget: N/20 spawns" becomes "budget: N/20 research and truth spawns · N verifier shards".

### P: docs

- `docs/routines.md:57`: "each audit spawns at most 20 sub-agents" becomes "each audit spawns at most 20 research and truth sub-agents, its verifier passes under their own cap".
- `docs/pipeline.md:69` and `docs/architecture.md:397`: the file also holds the `unaudited` queue (July to September, high and critical).
- `prompts/cleanup-coordinator.md` § retirement: do not remove `legacy_review.py` and its state file while `--unaudited --stats` shows open entries.

### Integration

- `tools/fetch_source.py` `cache_manifest`: add a column `text_sha256`, computed like `sha256` over the text without the line `^fetched: ".*"$`. `claim_ledger.same_page` already uses it when both rows have it. Until then an edit that keeps a page's exact length goes unnoticed. The writer that prints `bodies.tsv` (line 7764) needs the column at the end.
- `CLAUDE.md` § Key commands: the `claim_ledger.py` row gains `--settled-rate`, the `legacy_review.py` row gains `--unaudited`, the `run_summary.py --unconfirmed-since` row "and the claims no pass has read since".
- `.claude/memory/operator-directive-2026-10-19-audit-budget.md`: add the 2026-12-25 decision (20 is for research and truth spawns, the unaudited queue is primary work).
- Stage `state/legacy_review.json` with the commit.

### K

No `check_run.py` change needed.

## Open points

1. **The proposal's numbers need correcting with the operator**: 16 entries without any verdict and 80 with an old whole-entry verdict, and about 4 USD saved against about 7 spent. Recommendation: keep both parts and tell the operator.
2. **Looser page test.** A page whose length moved by 2% or less held 106 claims and no defect on 12-20, 28 claims and 1 defect on 12-13. Recommendation: decide after two audits, from the sample's rate and with `text_sha256` in place.
3. **Entries only the last audit touched** are in the window and are read again whole. Reading only their unread fixes would save more than the settled rule. The operator did not approve that, so I did not build it.
4. **Unread text on intel fires that ended CLEAN** (12-22 and 12-23). Recommendation: K lets `publish_run.py push` warn when `claim_ledger.unread_fixes([(run_id, entry_ids)])` is not empty. It takes a few seconds and catches the gap the same day.
5. **Shallow clones.** The unread list needs each fire's base commit. This clone holds 51 commits, back to about 12-14. The tool says so when a base is missing and names the `git fetch --deepen` command.
