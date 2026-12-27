# Lane w1-e: the Danfoss correction and the double Microsoft IIS (items 1.1 and 1.7)

Read `work/platform-review-2026-12-27/spawn.common.md` first.

## 1.1 Danfoss

**Goal.** The August entry on CVE-2026-129713 says no firmware fixes the flaw. Software 5.5.2 does. A row stands in `state/coverage_backlog.md` since 2026-12-27.

**First check.** `git log --oneline -5 -- <the entry file>` and the entry's `updates[]`. If a fire or an audit has corrected it already, change nothing, and say so.

**If not corrected.** Write one `correction` record through `python3 tools/entry_record.py` (`--help`, and `outline` first): the action, the takeaway and a `cves[]` row move to the current state, and the wrong sentence is fixed where it stands. No change line (the entry is older than 30 days). Do not shorten or rewrite anything else. Read `python3 tools/prompt_section.py cti-run --list` and the section "Updating an existing entry" for the form. This session is not a fire, so find how an interactive session names its record (earlier platform reviews did it: `grep -rn "platform-review" entries/ | head -3`), and use the id `2026-12-27-platform-review` in that form if the tool allows it. The source for 5.5.2 is in `work/platform-review-2026-12-27/review/pipeline.md` § "T1. Danfoss" (lines 7 to 42). Use only what a cited page states. If the page cannot be read from this sandbox and no cached body under `work/` holds the sentence, do not write the record: report what is missing. Then strike the row in `state/coverage_backlog.md` in the file's own way for a closed row.

**Check.** `JINA_API_KEYS= JINA_API_KEY= python3 tools/check_run.py --all --fast` if that form exists, else the narrowest gate call that covers one entry. Paste its last line.

## 1.7 Registry

**Goal.** Microsoft IIS is registered twice in `entities/registry.yaml` (`work/platform-review-2026-12-27/review/site.md` § 10 and `review/pipeline.md` if it names the keys). One key stays canonical. The other becomes a tombstone with `merged_into: <canonical-key>`, its `relations[]` and aliases move to the canonical record, and entries are left as they are unless the gate demands canonical keys (then say which entries, and do not edit them without a changelog record). Rules: `docs/pipeline.md` § Entity registry, `.claude/memory/entity-registry-graph.md`, `.claude/memory/product-entities.md`.

**Check.** `python3 tools/state_edit.py check`, and the registry's own test if one exists.

**Scope.** The one Danfoss entry file (through the tool), `state/coverage_backlog.md`, `entities/registry.yaml`. Nothing else.

**Skills.** `engineering:debug` if a gate fails for a reason you do not see at once.

**Output.** `lanes/w1-e.md`, return as the common brief says.
