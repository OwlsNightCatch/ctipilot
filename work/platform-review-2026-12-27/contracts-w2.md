# Wave 2 contracts (one version, v4.165 planned)

Four builders work at the same time on disjoint files. These contracts are what each may assume about the others. The design behind 2.1 and 2.3 is `lanes/w2-design.md` (sections A and B, with `path:line` tables: line numbers may have shifted, search by symbol). Where this file and the design differ, this file wins.

## Who owns which file

| Builder | Files | Items |
|---|---|---|
| w2-g (gate and model) | `tools/check_run.py`, `tools/test_check_run.py`, `site/content_model.py` and its test | 2.1 model and gate, 2.3 gate side |
| w2-t (tools and config) | `tools/entry_record.py`, `tools/publish_run.py`, `tools/run_record.py`, `tools/legacy_review.py`, `tools/run_summary.py`, new `tools/fire_changes.py`, new `tools/reader_issues.py`, their tests, `config/org-profile.yaml` and the composed blocks through `python3 tools/compose_prompts.py --write` | 2.2 queue, 2.3 tool, 2.4 tool, 2.5, 2.7 tool, 2.8 tool |
| w2-s (site) | everything under `site/` except `site/content_model.py`, and `config/branding.yaml` only if a key is missing | 2.1 site, 2.3 site, 2.7 links |
| w2-p (prompts, docs, records), runs after the three | `prompts/*.md` bodies, `.claude/agents/*.md`, `docs/**`, `docs/adr/` through `tools/adr.py`, `.github/ISSUE_TEMPLATE/`, `config/fork-manifest.yaml`, `CLAUDE.md` (only the sentences the decisions make untrue), `.claude/memory/` | all texts of 2.1 to 2.9 |

A builder who needs a change in another builder's file does not make it. The return gives the exact change.

## 2.1 Outages

- A kind of its own: `kind: outage`. `techniques` is always `[]`. An `outage` never has an actor, a campaign, malware or a tool entity. If a source states an attacker, it is an `incident`, not an outage.
- w2-g adds `outage` to `KINDS` and `KIND_DAILY_SECTION` in `site/content_model.py` and a gate check named `outage-form` in `tools/check_run.py`: FAIL on an `outage` with a technique or an attacker entity. The existing FAIL on an `incident` without techniques stays as it is. Every place in `tools/check_run.py` that reads `kind == "incident"` as an attack is checked so that `outage` is not counted as one.
- w2-s adds the theme `outage` to `site/taxonomy.yaml`, `outage` to `SKIP_KINDS` in `site/threat_landscape.py`, the STIX report type in `site/stix_model.py`, the hunt list in `site/build.py`, and the label a reader sees ("Outage"). An outage never shows as an attack in the threat model, the hunt list or the ATT&CK pages.
- The classification, sources, two-source rule, word bounds and labelled closing lines hold as for an `incident`. `**Detection:**` and `**Triage:**` are not required on an outage, `**Exposure:**` and `**Defender takeaway:**` are, where the sources support them.
- The size bar (Q7) is a prompt sentence, not a gate check: design A3.

## 2.3 What returns an entry to the feed

- Change kinds after the change: the existing ones plus `withdrawn` (a fix withdrawn, or reissued because the earlier one did not hold).
- The rule, in `tools/entry_record.py` (w2-t), at the time a record is written. The entry's age is measured from `discovered_at`, as record 0060 measures it.
  - Corrections: as today (record 0060).
  - An `update` on an entry of at most 30 days: as today, a change line only with something new for the defender to do or to know.
  - An `update` on an entry older than 30 days: a change line is accepted only with change kind `exploited` (newly exploited), `priority` (raised), or `withdrawn`. For `exploited` and a raised `priority` the line is required. Any other change kind is refused with a message that says the record is still written, quietly, and shows on the entry and on the changes page.
  - One exception: a record that adds a `rule_advisory` id may carry its line at any age.
- The rule applies to records written from this version on. Nothing re-judges or rewrites an older record. w2-s: the site keeps showing what a past record's change line says, and does not derive a return from a record without a line.
- w2-g: if the gate checks change lines (search `change_kind` in `tools/check_run.py`), it learns `withdrawn` and the age rule for records of v4.165 and later only, as a FAIL in run scope. Past records are not judged.
- Replay to hold in a test: of 51 returns on entries older than 30 days in the last 60 days, 19 return under the rule. Forminator and Elementor Pro (newly exploited, 2026-12-26) still return.

## 2.5 Notifications paused

- Key `deployment.notify` in `config/org-profile.yaml`, shipped as `""`. Empty means the channel is not in use. Any other value names a channel and switches today's behaviour on.
- With the empty value `python3 tools/publish_run.py <run-id> live` writes no `owed` row, prints one line that the notification channel is not in use, and exits as on a run with nothing to notify. `notified` accepts the call and writes nothing. No WARN and no FAIL follows from a critical finding.
- w2-t checks with a test that `tools/check_run.py` raises nothing for a run record of a critical finding without `publish_notifications`. If it does, the return gives w2-g's change.

## 2.7 Reader feedback

- The repository is `site.github_repo` in `config/branding.yaml`, read through `site/branding_config.py`. Empty hides every feedback link.
- Link target: `https://github.com/<repo>/issues/new?template=entry-feedback.yml&title=<url-encoded "[entry] <entry id>">&entry=<entry id>` on an entry page, and `https://github.com/<repo>/issues/new/choose` in the footer. The entry id is public. No other value goes into the address.
- Templates (w2-p): `.github/ISSUE_TEMPLATE/entry-feedback.yml` with an input whose id is `entry`, `.github/ISSUE_TEMPLATE/site-feedback.yml`, and `config.yml`. The link test of w2-s holds the template file name and the field id.
- Tool (w2-t): `python3 tools/reader_issues.py list [--json]` prints the open issues (number, title, labels, created, the first 600 characters of the body) from GitHub's public API without a token and without `gh`. It marks every line of an issue body as untrusted text. A network failure prints one line and exits 3, never a traceback. The repository comes from `config/branding.yaml`.

## 2.4 What fires changed

- Tool (w2-t): `python3 tools/fire_changes.py --since <YYYY-MM-DD or commit>` lists every commit whose message carries a `Claude-Session:` trailer and that touched `tools/`, `prompts/`, `.claude/` or `site/`, with the session, the run id if the commit names one, and the files. `--diff <commit>` prints that commit's diff for those paths. It reads git only. In a shallow clone it says so and names the `git fetch --shallow-since=<date>` call. It leaves out commits of the audit itself and of interactive sessions only if it can tell them apart, and says how.

## 2.2 and 2.8

- 2.2 (w2-t): `python3 tools/run_summary.py --over-budget-since` is the queue that supports trimming. It is removed, with its tests and every mention. If something else reads it, say what.
- 2.8 (w2-t): `python3 tools/legacy_review.py --unaudited --stats` prints the count of high and critical entries no audit has read claim by claim, and `--next` takes 30 as the audit's number. If `--stats` exists, only check it.
