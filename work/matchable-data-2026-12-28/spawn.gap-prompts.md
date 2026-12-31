# Brief: gap analysis of prompts, agents, config and composition (step 1b, read only)

Read `work/matchable-data-2026-12-28/task.context.md` first, then `task.parts.md`
§ Parts 2 to 5. You change nothing in the repo except your report file. You may
run `python3 tools/compose_prompts.py --check`, `python3 tools/prompt_section.py
cti-run --list` and tests.

## Goal

The coordinator plans four changes that reach the agents of a fire: structured
version ranges on new entries (Part 2), a short description of each product
(Part 3), intel providers over MCP as config (Part 4), and detection as a list of
items with optional code plus a config block that says how detection is written
(Part 5). He needs facts with file and line to brief implementers.

## Read

`prompts/cti-run.md` (by section: `python3 tools/prompt_section.py cti-run
"<heading>"`), `prompts/verification.md`, `prompts/quality-audit.md` (the parts
that build on the intel run), `prompts/rule-admitted.md`,
`prompts/computed-advisory.md`, `prompts/CHANGELOG.md` (the top entries, for the
form), `.claude/rules/prompt-editing.md`, `.claude/agents/cti-research.md`,
`.claude/agents/cti-verification.md`, `tools/compose_prompts.py` and its test,
`config/org-profile.yaml`, `docs/customization.md`, `docs/private-deployment.md`,
`intel/README.md`, `.claude/settings.json` (read only), `.mcp.json` if one exists,
the decision records 0001, 0005, 0007, 0008, 0030, 0038, 0043, 0055.

## Questions to answer, each with file and line

1. **Composition.** How `compose_prompts.py` works: the managed blocks (markers,
   names, target files), how one config key becomes text in a block, how an empty
   value renders (nothing at all, or a line that says "none"), and what `--check`
   compares. What adding two new config sections (intel providers, detection
   methods) needs: code, tests, docs. Show the smallest existing example of a
   section that renders nothing when empty.
2. **The org profile.** The top level keys of `config/org-profile.yaml`, which are
   empty as shipped, how the file documents a key, and where
   `docs/customization.md` describes them. How an instance overrides values.
3. **Entry composition rules.** In `prompts/cti-run.md` Phase 4: the frontmatter
   keys of `cves[]` (what `affected` and `fixed` are today), `affected_products[]`,
   the labelled lines (`**Exposure:**`, `**Detection:**`, `**Triage:**`,
   `**Defender takeaway:**`), the word bounds and how code blocks count toward
   them, and the exact wording of the Detection rule today (telemetry class first,
   platform anchor, sign).
4. **Every text that forbids rule code or query code today.** Search the whole
   repo outside `entries/`, `runs/`, `retros/`, `work/` and `state/` for the rule
   (words such as YARA, Sigma, Suricata, "rule code", "detection rule", "query",
   KQL-like names, "never rule code"): `CLAUDE.md`, `prompts/`, both agent
   definitions, `docs/goals.md`, `docs/pipeline.md`, `docs/adr/0001`, `docs/adr/
   0008`, `README.md`, the site texts (about page, `llms.txt`), memory files.
   File, line and the sentence. This list becomes the edit list of the detection
   decision, so it must be complete. Mark which are accepted decision records
   (never rewritten).
5. **Research agent output.** What a `cti-research` worker returns per item (the
   findings YAML: keys, claim rows), where version facts and product names appear
   in it, and where a duty "fill structured ranges from the cited source" and a
   duty "say what the product is, from the vendor's page" would attach. How claim
   rows reach `tools/claim_ledger.py` and the verifier.
6. **Verifier.** The finding categories F1 to F18 in short, which of them would
   cover a wrong structured range, an unsupported product description, detection
   code that does not follow from the sources, and an indicator inside code. What
   the verifier reads as ground truth for `closed_sources`.
7. **Closed sources today.** The drop contract of `intel/README.md`: file names,
   front matter, how an entry cites a drop, what S5 does, and what the
   `closed-source` check wants. What an agent that queried an MCP provider would
   have to write so that this contract holds unchanged.
8. **Tool lists.** The `tools:` line of both agent definitions, any `mcpServers`
   key, any MCP mention in the repo. How spawn briefs are written
   (`work/<run-id>/spawn.<name>.md`) and by which prompt section, so that a brief
   can name the providers a subagent may use.
9. **Run record.** Where a fire records that a source was not read or failed, so
   that "provider not read" has a place (`tools/run_record.py`, keys).
10. **Versioning.** The current prompt version banner, the form of a changelog
    entry, the lockstep rule, and what `check_run.py` checks about it.
11. **Other prompts that compose entries:** `rule-admitted.md` and
    `computed-advisory.md`. Which rules they repeat from Phase 4 (Detection line,
    `cves[]`), so that a change of the rule is made in every place.
12. **Anything in the task context that is wrong** against the repo at HEAD.

## What you write and return

Write the full answers to `work/matchable-data-2026-12-28/report.gap-prompts.md`,
as long as the facts need. Add at the end the smallest design you would choose for
the prompt and config side of Parts 2 to 5, the files it touches and its risks.
Return at most 400 words: the findings that change the plan, and your recommended
design in a few lines.
