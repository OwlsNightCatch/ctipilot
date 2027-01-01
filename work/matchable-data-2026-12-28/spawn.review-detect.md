# Brief: review of stream `detect`

You review a change that another agent wrote, in the repo at
`/Users/galdor/Local/ctipilot`. You did not write it and you do not see its
author's reasoning: do not read `work/matchable-data-2026-12-28/done.detect.md`.
You change no file of the repo. Scratch (invented entries, test scripts) goes
under `$TMPDIR`. You write one file, your report.

## What the change was asked to do

Read `work/matchable-data-2026-12-28/spawn.detect.md` (the implementer's brief),
`task.context.md`, `task.parts.md` § Part 5 and `decisions.md` D11, D13 to D18 in
the same folder. The operator's words that allow the change: "Code for detections
is allowed, especially certain queries or similar. Allow this only for the
detection / hunting part".

## The diff

Uncommitted, in the working tree. A second stream edits other files at the same
time (`tools/vuln*.py`, `tools/merge_state.py`, `tools/publish_run.py`,
`docs/vulnerability-layer.md`, `docs/adr/0082-*`, the section on vulnerability
rows of `docs/pipeline.md`): those are not yours to review, and a failing test
that belongs to them is not a finding. The files of this stream:

```
git diff -- CLAUDE.md README.md .claude/agents .claude/memory config/org-profile.yaml \
  docs/adr/0001-no-iocs.md docs/adr/0008-triage-ready-vendor-neutral-entries.md docs/adr/README.md \
  docs/customization.md docs/goals.md docs/pipeline.md prompts site/taxonomy.yaml \
  tools/check_run.py tools/claim_ledger.py tools/compose_prompts.py tools/entry_record.py \
  tools/fixtures/filled-profile.yaml tools/word_budget.py tools/test_check_run.py \
  tools/test_claim_ledger.py tools/test_entry_record.py tools/test_word_budget.py
```

plus the new file `docs/adr/0083-detection-code-is-allowed-in-the-detection-part-of-an-entry.md`.
`prompts/CHANGELOG.md` is over 1 MB: read only its diff.

## What to check

1. **Every point of the brief**, 1 to 8: built, built as decided, or missing.
2. **The hard invariant.** Read every changed sentence about indicators and rule
   code in `CLAUDE.md`, `prompts/cti-run.md`, both agent definitions,
   `docs/goals.md`, `docs/pipeline.md` and the rendered line of
   `tools/compose_prompts.py`. The rule against indicators must stand whole in
   each place. Code must be allowed in the detection part only. No two texts may
   contradict each other. Search the repo (outside `entries/`, `runs/`, `retros/`,
   `work/`, `state/`) for a text that still forbids rule code in general, or that
   now allows it outside the detection part. Quote what you find.
3. **Old entries.** No file under `entries/`, `runs/`, `retros/` or `state/`
   changed (`git status`). For every entry on file the Detection text, the word
   counts and the claim ids are what they were: test it yourself against `git
   stash`-free means, for example by importing the old module from `git show
   HEAD:tools/word_budget.py` into `$TMPDIR` and comparing over all entries. Do
   not stash or reset anything: another agent is working in this tree.
4. **Try to break the gate.** Build invented entries in `$TMPDIR` (copy a recent
   real entry and its run record as a base, and find how the gate's own tests
   build fixtures) and report for each case what the gate says. It should refuse
   every one of the first group and accept the second:
   - refuse: a fenced block in the summary, in an action, in a changelog section,
     under the Triage line; a block with an empty line inside; a block one empty
     line below its item; two blocks under one item; an unknown format; a format
     that only an instance config would allow; `source` without a license;
     a block with a file hash, an IPv4 address, an IPv6 address, a domain, a URL,
     a defanged domain (`example[.]com`), an attacker-style file name; a Sigma
     rule without `logsource`, with a `condition` that names an undefined
     selection, with invalid YAML; a Detection part of a new-version entry that
     is one paragraph, or a list whose item opens with a class that is not in the
     taxonomy.
   - accept: a plain list of two items without code; a Sigma rule that names a
     legitimate system binary and a standard path (for example a web server
     worker process that starts a shell); a `commands` block with ordinary
     system commands and a standard log path; an old-version entry with a
     one-paragraph Detection line; an update record on an old entry.
   Say where the indicator scan is too weak (what passes that should not) and
   where it is too strict (what a legitimate rule needs and cannot write).
5. **The ledger and the verifier.** Does every code block get a claim, bound to a
   citation the verifier can open? What does a `derived` block rest on when its
   item has no citation? Does the verifier definition say what to do with a
   block, and is an indicator in a block a blocking finding?
6. **The config.** With `detection` empty, `python3 tools/compose_prompts.py
   --check` passes and the composed blocks contain nothing about it. With the
   filled fixture, the rendered text reaches the run prompt, the research
   definition and the verifier context. A profile that lists a format makes the
   gate accept that format. No commercial product, query language or vendor
   schema is named in any public file of the diff (search the diff).
7. **Versioning.** One banner version in `cti-run.md` and `quality-audit.md`, one
   changelog entry, no release tag in prompt text, the composed files in sync.
   Record 0083: status, deciders, the operator's quoted words, alternatives, a
   reopen condition. Records 0001 and 0008: only the status line changed.
8. **Prompt growth and clarity.** How many words did `prompts/cti-run.md` and
   each agent definition gain? Is any new rule stated twice? Is the worked
   example in `prompts/entry-template.md` one that the gate accepts?
9. **Writing rules of the repo:** plain short sentences, no em dash in any text a
   reader sees, English.

## Commands

```
python3 tools/test_word_budget.py; python3 tools/test_check_run.py; python3 tools/test_claim_ledger.py
python3 tools/test_entry_record.py; python3 tools/compose_prompts.py --check; python3 tools/compose_prompts.py --selftest
python3 tools/test_prompt_commands.py; python3 tools/test_fork_sync.py; python3 site/test_build.py
python3 tools/check_run.py --all    # failures of test_adr (0082), test_vuln* and test_filled_profile may belong to the other stream: say which
```

## What you report

Write `work/matchable-data-2026-12-28/review.detect.md`: findings ordered by
severity, each with file and line, what you did to see it and what would fix it.
Separate "must fix before this lands" from "should fix" and "note". Then the table
of the break attempts with the gate's answer for each, and the last lines of each
command. Return at most 350 words: the must-fix findings and your verdict.
