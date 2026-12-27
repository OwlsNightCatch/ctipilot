# Lane w2-t: tools and config of Wave 2

## 2.3 The feed rule (`tools/entry_record.py`)

- An `update` on an entry more than 30 days old (`discovered_at` to the record's `at`, limit included) returns only with kind `exploited`, `priority` (raised) or `withdrawn`. The first two require the line. Every other kind is refused, and the message says that the record is still written, quietly, and shows on the entry and on the changes page.
- `withdrawn` stands on a diff: a CVE that had a fix has another `fixed` text or lost `patch-available` (`withdrawn_fixes`). It is allowed at any age and priority and never required. The tool cannot tell a withdrawn fix from a newer version, so the composer declares it and the verifier reads the claim.
- On an old entry with such a diff and no line, the tool prints a NOTE that asks whether the fix was withdrawn or reissued. In the 60 days it would have asked on 13 of 72 updates.
- A record that adds an id to `rule_advisory.ids` keeps an `action` line at any age.
- An internal record that hides a first fix or a new task still fails, whatever the age.
- `record_problems(..., aged_updates=False)` switches the rule off for a run before v4.165. `tools/check_run.py` (w2-g) already passes it.

**Replay** over git, 60 days to 2026-12-27T09:00Z, nothing written: 236 returns, 185 young and 51 old. Of the 51, 18 need the line (newly exploited, 7 of them raised too). One more, Cisco Secure Email Gateway of 2026-11-04, counts as withdrawn by the design's reading of its text. That makes 19. Forminator and Elementor Pro (2026-12-26) return. 12 of the 51 have a diff that would allow `withdrawn`, Cisco among them, so the composer's honesty decides on the other 11. The test holds the 51 cases as a table of required and supported kinds, without entry ids, so it runs in a shallow clone and in an instance.

## 2.5 Notifications paused (`tools/publish_run.py`, `config/org-profile.yaml`)

- `deployment.notify: ""` ships. `live` prints one line and writes no `owed` row. `notified` prints one line, writes and commits nothing, exits 0. Any other value turns on today's behaviour.
- `compose_prompts.py --write` changed no file, `--check` is in sync: no composed block shows this key.
- The gate raises nothing for a critical finding without `publish_notifications`: a test calls `notification_problems` on such a record a week later. w2-g needs no change.
- `run_record.py notify`, the plumbing behind it, still writes when called directly. No change was needed there.
- `compose_prompts.py` does not validate the key. An unreadable profile counts as no channel.

## 2.4 `tools/fire_changes.py`

It joins commits by the `Claude-Session:` trailer. A session is a fire when it committed a new run record `runs/<date>/<run-id>-intel.md` or a commit titled `run: <run-id>-intel`. Audits and other sessions are left out and named on one line each. The run record was added as a key because three fires (10-27, 11-03, 11-11) used the title "intel run ...".

**On this repository since 2026-12-20: 2 fire commits, not three.** `1329d084a` (`tools/fetch_source.py`) and `b896c4219` (a memory file), both of 2026-12-25T0355Z-intel. The next older one is `4378df793` (2026-12-04, `tools/check_run.py` and its test). Since 2026-10-01 it finds 25 commits, and 15 fires among them touched `tools/` or a hook. The record of 2026-12-26 says 11 of 83. I did not look into the difference.

## 2.7 `tools/reader_issues.py`

Live read of `api.github.com` from this sandbox, with the host declared for the command: `# Open issues of OwlsNightCatch/ctipilot: 0`, exit 0, no token and no `gh`. Without the host declared: one line, exit 3. This proves the public API is enough. It does not prove that the routine's container may reach `api.github.com`. Because no issue is open, the marking of a real issue is proven by canned answers only.

## 2.2 The trim queue

`run_summary.py --over-budget-since` is gone, with `--limit` (only it used it) and its test. Mentions in `tools/word_budget.py` and `tools/window_review.py` are reworded. `word_budget.TRIM_FACTOR` stays, because `tools/check_run.py` (`changelog-fields`, the `trim` branch) still reads it.

## 2.8 The old entries

`--stats` existed: `96 open, 16 of them without any audit verdict`. `--next 30` prints 30. The help text says 30.

## Files outside the contract's table

- `tools/word_budget.py`, `tools/window_review.py`: one sentence each, because the contract asks for every mention.
- `tools/fixtures/filled-profile.yaml`: `notify: "push"`. `test_fork_sync.py` fails on a profile key without a made-up value there.

## Fix round after the cold review (points 1, 7, 8)

- `tools/fire_changes.py` prints a full UTC time seven days before the asked date. A test clones a shallow repository, runs the printed call and gets exit 0. The same test fails on the old print. Left open: after a pause of more than seven days before the asked date the clone can still look too short, so the prompt should say "repeat once".
- `tools/window_review.py` no longer prints the analyses over their bound. Their test is gone.
- `tools/reader_issues.py` shows a form issue field by field, each cut at 400 characters, at most 10 headings, every line marked. A text that does not open with a `### ` line keeps the cut at 600.
