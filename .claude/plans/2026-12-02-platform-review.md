# Platform review plan (v4.26): cost, quality, coherence

Working plan for the 2026-12 platform review on branch `claude/platform-review-k7x2`.
It is the durable state of the work: after a context compaction, read this file
first, then `git log --oneline origin/main..HEAD`, then continue at the first
unchecked item. Update the status marks and the "Done so far" log in the same
commit as the work they describe.

Pushing a `claude/**` branch auto-merges to `main`, and the next routine fire
(daily ~03:55Z) runs whatever is on `main`. So push only coherent states:
additive tools first, then the prompt version (v4.26) as one consistent unit
together with the tools it names. Never push a half-edited prompt.

## Goal (operator, verbatim essence)

World-class, actionable threat intel for Tier 2/3 analysts; agents find all
relevant threats; every issue resolved; token usage of daily runs cut at the
same or better quality (minor findings, verifier refetching); platform,
workflows and prompts, not content; everything coherent and correctly
formatted. Plus the audit task spec (10 ranked changes) and five intel-fire
retrospectives (2026-11-28 .. 2026-12-02).

## Evidence and cost model

- Cost is roughly context size times turns, per agent. Cache reads dominate
  (71M cache read for one fire).
- Intel fire 12-02: research S1-S4 ~1.65M, DR ~0.52M, verifier 4 iterations
  ~1.79M, 2 h 10 min. Main context: cti-run.md ~68k, prior_coverage.json ~56k,
  state digest ~45k before any work.
- Audit 11-29: 3 h 49 min, verifier 8 iterations 4.19M (73% of wall time),
  main agent 424 turns at ~415k context.
- Verifier: 60-90 URL refetches per pass, never converges (random walk over
  low-confidence nits), post-fix passes over-scoped to the full ledger.
- Stop hook (`~/.claude/stop-hook-git-check.sh`, harness launcher settings, not
  in the repo) fires on every end-of-turn with a dirty tree; each costs a full
  context turn. Fix on our side: never end a turn mid-run (foreground parallel
  spawns, blocking waits), and say so in the prompt.

## Workstreams and status

Legend: [x] done and committed, [~] written but not tested/committed, [ ] open.

### W1 Tools (additive, safe to push)

- [x] `tools/coverage_lookup.py` brief/check/entity (compact 10.5k-token index
      replaces the 56k prior_coverage.json read; full records on demand).
- [x] `tools/plan_sweep.py` slices + mechanical feed probe (quiet sources
      skipped; slice.Sn.md for agents; probe.json).
- [x] `tools/fetch_source.py` shared body cache (`--run`, `--fresh`,
      `--max-chars`, `cached`, `manifest`).
- [x] `tools/check_run.py --fast` (cache-only page checks, no tool suites).
- [x] `check_run.py` citation-tokens WARN (dates, versions, CVSS on the cited
      page; revision-history flag; absence clauses exempt) + 4 tests.
- [x] `.gitignore`: quote-bodies/ and bodies/ ignored; bodies.tsv manifest is
      the committed record (operator-reversible decision, report it).
- [x] `tools/run_record.py` facts / fill / restamp / subagent / publish /
      verification ingest+render (+ tools/test_run_record.py, 9 tests). Facts
      diff against work/<run-id>/base.sha (Phase 0 must write it on intel
      fires too). `(low confidence)` = advisory in ingest. Note: on the 12-02
      fire this rule turns iteration 4 into CLEAN (1/1/3 → 0/0/5).
- [x] `check_run.py` run-facts WARN (pre-commit only), fetch-failure-ids
      WARN (v4.26+), dedup entity-overlap message names references[] as the
      reviewed path, gate.log not teed for --fast or committed records.
- [x] `tools/state_edit.py` (cve add/bump/remove, source --set/--note,
      source-add, check) + tools/test_state_edit.py. Registry stays an Edit
      append (text-level, merge_state handles it).
- [x] `tools/claim_ledger.py`: `--iteration N --role first|post-fix|confirmation
      [--shards K] [--sample 0.25] [--classes a,b]` writes scope.iterN[.sK].yaml
      with tags, why, fetch (fresh|cache) and cached passages; title and
      sourcing_note are claim surfaces; post-fix = changed + same surface and
      restating fields of touched entries + class sweep (F13/F14/F5/F18 codes
      and the class column of remediation.iterN.txt) + seeded 25%; shards by
      entry, confirmation rotated; `--coverage` reads scope and shard files.
      12-02 trial: post-fix 131/232 claims, 2 shards, cached bodies for most.
      Remediation file (both tools): work/<run-id>/remediation.iter<N>.txt,
      `<n> | applied|declined|partial | <class or -> | <text>`.
- [x] `tools/run_summary.py`: `backlog_open`, `unregistered_failure_ids`
      split from fetch gaps, `--brief PATH` compact markdown digest (~1 KB vs
      190 KB JSON). Small-pool rotation is moot: plan_sweep does not exclude
      recent attempts unless asked.
- [x] `check_run.py` small fixes: ioc-scan exempts four-part versions the
      entry's cves[] affected/fixed name; entry-future-timestamp FAIL;
      citation-cve raw HTML strips nav/script/comments/hidden/attributes;
      fetch-failure-ids WARN; `_main_words` already excludes URLs (no change).
      Dedup overlap: the existing remedy is references[]; message now says so.
- [x] `tools/kev_window_diff.py`: no overwrite without `--force`;
      KEV-CONTRADICTED rows (+ tools/test_kev_window_diff.py).
- [x] `tools/source_health.py --only <id>` and `--if-older-than HOURS`;
      state file one record per line, history compacted to counts + flagged
      ids (4.5 MB / 147k lines → 248 KB / 372 lines; ~20k-line churn per fire
      gone); merge_state uses the same serializer. Prompt must switch the
      fire to `--if-older-than 20` plus `--only` for touched sources.
- [x] `fetch_source.py`: keys dead in this process are never re-probed (only
      disk-cached dead keys get one rotating re-probe per invocation);
      `news-search QUERY [--langs de,fr,it --days N]` Google News recipe
      (pointers only, cite the publisher article) + test_fetch_source_news.py.
- [x] Spawn-prompt persistence: prompt rule (work/<run-id>/spawn.<name>.md).

### W2 Verifier loop redesign (prompt + agent + tools)

Decided design:
- `(low confidence)` findings count as advisory; NEEDS_FIXES only on a
  normal-confidence truth/editorial finding.
- Confirm-before-reverse: the main agent re-reads the cited passage before
  applying any finding that reverses or removes a claim (intel and audit).
- Roles: first (full ledger, fresh fetch), post-fix (scope file from
  claim_ledger: changed + remediated entries' other claims + earlier defect
  classes + seeded 25%, reads cached bodies, refetch only changed claims or
  living advisories), confirmation (full ledger, fresh fetch, cold; may be
  split into 2 parallel shards).
- Double-CLEAN, cap 8, fail-open, early-exit rule 5 kept.
- Canonical phrasing for publisher revisions, dates, scope words; settled
  F5-vs-advisory rule for an uncited cves[].cvss.
- Verifier writes no scratch outside work/<run-id>/.
- [x] `.claude/agents/cti-verification.md` rewrite (scope file input, shards,
      passages, cache, refresh, class sweep, rubric additions, slimmer).
- [x] `prompts/cti-run.md` Phase 5.7 rewrite.
- [x] `prompts/verification.md` alignment (check what it is first).
- [x] `prompts/quality-audit.md` verifier references + confirm-before-reverse.

### W3 Prompt slimming and phase changes (v4.26, one versioned unit)

- [ ] Measure: sections of cti-run.md by size; identify rationale/history
      paragraphs to move to docs/ (target: cut 25-35%).
- [ ] Phase 0: coverage_lookup brief (not prior_coverage.json), run_summary
      compact digest, plan_sweep probe, previous run notes + borderline drops,
      `.claude/memory/` read, open backlog rows from the digest.
- [ ] Phase 1: agents read slice.Sn.md, triage probe titles before drilling,
      relevance gate before drilling (one-line drops), body cache (`--run`),
      shared work/<run-id>/claimed.tsv, merge S2+S4 on a quiet probe,
      foreground parallel spawns, persist spawn prompts.
- [ ] Phase 3/4: deep reads only for table-heavy or contested items (scoped
      DR agents when will-publish > ~8), claim table first, title and summary
      last, modality kept, canonical phrasing, gate-pitfalls note, KEV-status
      cross-check, timestamps from the clock, entry_record.py.
- [ ] Phase 5.5: `check_run.py --fast` inside loops, full gate once before
      commit.
- [ ] Phase 6/7: run_record.py fill/facts/restamp/subagent/verification/publish.
- [ ] Never end a turn mid-run (stop hook); ignore commit nudges until Phase 6.
- [x] `.claude/agents/cti-research.md` slimming + findings contract facts[]
      vs assessment[] + no kev-window.txt writes + cache + claimed.tsv.
- [ ] Cross-fire exploited-CVE gap sweep (late exploited item route; decide
      PD-7 vs PD-11 handling or surface to operator).
- [x] Banner bump v4.26 in cti-run.md and quality-audit.md, CHANGELOG entry
      (Why / What changed / What stays, anchoring trade-off), compose_prompts
      --check.

### W4 Coherence, docs, measurement

- [ ] Audit item 9: measure page-revision detection on the 11-29 audit
      (committed bodies vs current pages vs truth-pass flags). Report only.
- [ ] docs: pipeline.md (run-record dialect, verifier roles), architecture.md,
      operating.md, routines.md, CLAUDE.md (commands table, guardrails,
      sub-agent description).
- [ ] docs note `docs/cost-and-quality-v4.26.md`: each change, the 11-29 /
      12-02 numbers it targets, how the next audit shows it worked.
- [ ] Full checks: all tools/test_*.py, site/test_build.py, check_run --all
      0 warn 0 fail, site/build.py no self-check warning.
- [ ] Commit in small commits, push with retry, report to the user
      (operator questions: bodies in git, stop hook, late exploited items,
      CERT-table CVEs in cves[]).

## W2/W3 execution protocol (prompt rewrite, compaction-safe)

- WIP of the prompt rewrite is committed locally and pushed ONLY to the
  non-merging backup branch `wip/platform-review-k7x2`
  (`git push -q origin HEAD:refs/heads/wip/platform-review-k7x2`). The
  auto-merging `claude/platform-review-k7x2` gets the prompt only when v4.26
  is coherent (all of cti-run.md, cti-research.md, cti-verification.md,
  verification.md, quality-audit.md, CHANGELOG, banner, compose --check,
  check_run --all). Delete the wip branch at the end.
- cti-run.md is rewritten in file order, one `##` section per step; after
  each, tick it in "Section progress" below and commit "WIP v4.26 ...".
- Slimming rule: keep every rule, drop history narration ("observed
  2026-07-12 ...", "v3.x introduced ...") because prompts/CHANGELOG.md holds
  it; collapse duplicates to one home and point to it; never weaken a hard
  invariant (CLAUDE.md list). Tool commands replace prose procedures.
- New names the prompts must use (all exist on the branch):
  run_summary.py --out S --brief B; build_prior_coverage.py <run> 14 then
  coverage_lookup.py brief/check/entity; plan_sweep.py <run> --window-hours N
  --now T (slice.Sn.md + probe.json); kev_window_diff.py (main agent only);
  fetch_source.py --run <run> extract|url|pdf (body cache), news-search;
  check_run.py --fast (loops) / full (once before commit); claim_ledger.py
  <run> --iteration N --role first|post-fix|confirmation [--shards K];
  run_record.py facts|fill|restamp|subagent|verification ingest/render|publish;
  state_edit.py cve|source|source-add|check; source_health.py
  --if-older-than 20 and --only ids; entry_record.py add|amend|diff;
  work/<run-id>/base.sha (Phase 0, after sync); spawn.<name>.md (spawn
  prompts persisted, spawn message points at it); claimed.tsv (research
  agents claim items: `<agent>\t<CVE|url|entity>\t<note>`);
  remediation.iter<N>.txt (`<n> | applied|declined|partial | <class|-> | text`).

### Section progress (cti-run.md)

- [x] banner + mission + CRITICAL
- [x] Prime directives
- [x] Org profile / watchlist / classification (managed blocks untouched)
- [x] Execution environment
- [x] Phase 0
- [x] Phase 1
- [x] Phase 2
- [x] Phase 3
- [x] Phase 4
- [x] Phase 5
- [x] Phase 5.5
- [x] Phase 5.7
- [x] Phase 6 / 7
- [x] Quality gates / Output / META
- [x] cti-research.md (48.8k chars from 97k; claims: rows, DR helpers, news-search, coverage_lookup entity)
- [x] cti-verification.md (36.6k from 44.6k; scope file, roles, shards, passages as pointers, canonical phrasing, F5 cvss, low confidence advisory, class tag)
- [x] verification.md (CVE owner rule, gate checklist, Phase 5.7 summary, PD-7 (e))
- [x] quality-audit.md (guards #10/#8, plan_sweep slices for G1-G3, coverage_lookup, spawn.T<batch>.md, cached bodies, passage in truth files, confirm-before-reverse Phase 4, generated facts in report, Phases 5.5-7 readings, pre-existing advisory in run_record)
  - quality-audit.md notes: line ~20 cites guard #12 (check new numbering), line ~116 dedup paths incl registry.yaml (now coverage_lookup), guard #9 at line 32 is now #8.
- [x] CHANGELOG + banners + compose --check (v4.26 entry written; punctuation pass over cti-run, quality-audit, verification.md)

Style note for all new prose (operator preference): no em dashes and no
semicolons in docs, CHANGELOG, plan and chat. Format literals stay (the
`## <Type> — <at>` heading, `borderline-drop: <x> — <reason>`). Before the
v4.26 push, run a pass over the new prompt sections converting "; " to
sentences where it reads naturally.

Added during W3: `tools/attack_data.py --lookup ID...` (status, survivor of
a revoked id), used by Phase 4. Decided against merging S2+S4 on a quiet
probe: a merged agent's context grows over more turns, so it does not save
tokens, and the tools key telemetry by slice name.

## Resume protocol after compaction

1. `cat .claude/plans/2026-12-02-platform-review.md` (this file).
2. `git status --short; git log --oneline origin/main..HEAD`.
3. Continue at the first [ ] or [~] item of the lowest workstream. For the
   prompt rewrite also `git log --oneline -3 origin/wip/platform-review-k7x2`
   (WIP commits live there until v4.26 is coherent).
4. Keep file reads narrow (sed -n ranges, grep -n); never cat a whole prompt.

## Done so far (log)

- ef467ad6 tools: coverage lookup, sweep planner with feed probe, shared body
  cache, citation-token gate check.

Audit task spec (11-29 numbers for the docs note) is saved in the scratchpad at
/tmp/claude-0/-home-user/eb042f6f-885b-5a32-bdeb-a318bab19aa1/scratchpad/audit_task_684.txt
(transcript line 684 of the session jsonl, `queue-operation` content). Key numbers:
3 h 49 min wall, verifier loop 2 h 48 min (~73%), sub-agents 9.18 M (truth 3.56 M,
re-sweeps 1.43 M, verifier 8 passes 4.19 M), main 424 turns, 375 Bash, 176 M cache
read, ~415 K context per turn, ~600 refetches of ~75 pages, 28 findings (dates ~9,
meta-claims 6, wrong truth-pass fixes 3, scope/supersession ~4, sourcing 3, F18 1),
iteration 4 CLEAN refuted by 5 (6 truth defects in unchanged text), post-fix passes
over the full ledger on iterations 3, 4, 6, 7. Revisions caused 10 of 24 non-clean
entries and 3 of 4 factual errors (Cacti, GL.iNet, Java4Shell).
Added in W2: Phase 6 step 0 writes work/<run-id>/bodies.tsv (manifest was never written).
