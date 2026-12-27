# Lane w3-text: every text says the rules as they ship

Written 2026-12-27. Nothing is committed. Skills used: `engineering:documentation` (the guide), `engineering:architecture` (records 0071, 0072, 0075).

## Files changed

- **New:** `docs/vulnerability-rules.md`, the guide: how a rule is read, all words with the source of each value, the three actions and their order, the product groups, the limits, eight worked rules, how to try a change and read the replay, what `check` refuses, "Adding an action". It is linked from `docs/vulnerability-layer.md`, `customization.md`, `operating.md`, `private-deployment.md`, `architecture.md`, `pipeline.md` and `README.md`.
- **Records:** 0072 rewritten and renamed to `0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md`. 0071 and 0075 corrected. Index written. 0073 and 0074 needed nothing.
- **Docs:** `vulnerability-layer.md`, `pipeline.md`, `architecture.md`, `customization.md`, `operating.md`, `private-deployment.md`, `routines.md`, `README.md`, `site/README.md`.
- **Prompts:** `cti-run.md` (PD-11 exceptions, Phase 0 step 8), `rule-admitted.md`, `computed-advisory.md`, `verification.md`, `quality-audit.md` item 19, `check-run-fixes.md`, `architecture-challenge.md`, `CHANGELOG.md` entry 4.166.
- **Agent definitions:** `cti-research.md` (S6, S8), `cti-verification.md` (one paragraph). No ORG-PROFILE block touched.
- **Memory:** the file of 2026-12-27 (D22 to D27 verbatim, and the operator's words on what the entry rule is for), its index line (168 characters), one line in the file of 2026-12-26 that named record 0049.

`research-missions.md`, `entry-template.md` and `operator-patches.md` held no sentence of the old rule.

## Measured for the texts

Each example about any flaw in the guide was replayed over the 30 days to 2026-12-27. All rules in the guide were loaded by `load_rules`. GitHub could not be read in these replays (hourly limit), the first one excepted.

| Rules | Findings | Without an entry today | Leads a day | Waiting at the end |
|---|---|---|---|---|
| Shipped | 25 | 0 | 28.7 | 45 |
| Network edge, any age | 27 | 1 (Zyxel CVE-2022-0342) | 28.7 | 43 |
| Age 30 | 24 | 0 | 28.7 | 44 |
| Age 365 | 27 | 0 | 28.6 | 41 |
| Leads from 9.8 instead of 9.0 | 25 | 0 | 14.1 | 0 |
| `ignore` for `self-updating` | 25 | 0 | 28.2 | 31 |
| Fortinet by score | 27 | 1 (CVE-2026-149138) | 28.5 | 39 |

The `ignore` replay already ran with the new order.

**Against the day of the store's first entry** (the new line of the replay):

| Window | Rule earlier | Same day | Rule later |
|---|---|---|---|
| 11-27 to 12-27 | 9 of 25, by 1 day at most | 6 | 10 |
| 10-28 to 11-27 | 4 of 17, by 1 day at most | 1 | 12 |

An entry that is older than the first report of exploitation counts as later. The replay compares days, not hours.

## For the commander

1. **Complete one sentence twice:** "Against the day of the store's first entry: [the commander completes this]." in record 0072 § Consequences and in CHANGELOG 4.166 § Measured. The numbers above say that the rule was earlier in a minority of cases. The texts call it the fast path, as the operator put it, and claim no measured lead in time.
2. **`CLAUDE.md`**, texts below. Its link to 0072 is broken until then.
3. **`config/vulnerability-rules.yaml`** ends its head with "Guide: docs/vulnerability-layer.md". It should say `docs/vulnerability-rules.md`. The docstring of `rules_text` in `tools/vuln.py` names the old file too.
4. **The lead queue.** Record 0071 reopens when the queue does not empty for a week. The replay ends with 45 waiting at one fire a day. Example 3 of the guide (9.8 in place of 9.0) ends with 0. That is the operator's choice.

### `CLAUDE.md` § What this repo is

Replace from "One rule picks leads" to "(`prompts/computed-advisory.md`)." with:

> The rules of `config/vulnerability-rules.yaml` say what happens with each: an entry without triage (`prompts/rule-admitted.md`), a lead, judged like any candidate, or nothing. An entry by rule is the fast path: it is published with what stands today, and later fires enrich it. The tool also computes which CVEs concern the configured products, and an advisory that a rule about them made is composed, never triaged (`prompts/computed-advisory.md`).

### `CLAUDE.md`, hard rule "NEVER inflate volume"

Replace from "Two paths stand beside the gate" to "both are verified like every entry." with:

> A rule of `config/vulnerability-rules.yaml` with the action `entry` stands beside the gate ([0072](docs/adr/0072-rules-in-a-config-file-decide-what-becomes-an-entry-and-what.md)). As shipped, an exploited flaw in a well-known product, published at most 90 days ago, gets an entry without triage, and so does an affected product of the organization that such a rule names. A score alone makes a lead. The agent composes the entry and sets the priority by the same bars, and it is verified like every entry. Rules, thresholds and product groups stand in the config files only, never in a script. The operator changes them, and the audit recommends.

### `CLAUDE.md`, row of `tools/vuln.py`

Replace `\| replay --days N \|` with `\| rules \| replay --days N [--rules <file>] \|`, and the link at the end with `([docs/vulnerability-layer.md](docs/vulnerability-layer.md), the rules: [docs/vulnerability-rules.md](docs/vulnerability-rules.md))`.

## What is left of the old rule, and why

- `prompts/CHANGELOG.md` before 4.166, old audits under `docs/audits/`, and the superseded records 0046 and 0049: history.
- Record 0072: the operator's words and § Alternatives rejected. Record 0071 § Context.
- CHANGELOG 4.166: one sentence on what was built and replaced the same day, and the row "before D22".
- Memory: the operator's words of D1, verbatim.
- `prompts/cti-run.md:381` and `docs/adr/0028`: 9.0 as a bar of the research and of the relevance gate, no rule of the stream.
- Every other hit names a shipped rule, a file or a score as an example.

## Sizes in bytes

`prompts/cti-run.md` 177,336 at HEAD, 179,634 before this lane, 179,630 now. `prompts/quality-audit.md` 81,048, 82,656, 82,884.

## Checks

Keys blanked. `test_prompt_commands.py` 8/8, `compose_prompts.py --check` in sync, `adr.py check` 75 records and 0 problems, `test_fork_sync.py` 29/29, `test_vuln_known.py` 30/30, `test_vuln.py` 126/126. All links and anchors in `docs/`, records 0060 to 0075, the README and CHANGELOG 4.166 resolve.
`check_run.py --all --fast`: 35 pass, 2 warn, 0 fail. The two warnings are the skipped test suites. Not run: `site/test_build.py`, `test_vuln_rows.py`, the full gate.

## Fixes after the second text review

Items 2 to 8 and notes 9 to 16 of `w3-review2-text.md` are applied, except note 14, which needs two comment lines in the head of `config/vulnerability-rules.yaml` (not this lane's file). The sentences on "later" (item 1) were not touched. Sizes now: `cti-run.md` 179,556 bytes, `quality-audit.md` 82,908 bytes.

"Adding an action", an action without a layer word: `check` handles it, but `tools/test_vuln_known.py:122` fails on it until that line skips `None`. The guide tells the developer to change the line.

Third round of the rules lane (`w3-rules.md`): every sentence it names is applied, also the exception for own products in 0072 and CHANGELOG 4.166.
