# Lane A: direction and requirements

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/A.md`.

## Standard

The intelligence cycle and requirements management as FIRST's CTI material (the CTI SIG curriculum on first.org, the parts on intelligence requirements, PIRs and collection management) and the CTI capability maturity model (CTI-CMM, cti-cmm.org) describe them. Read the source text.

## Questions

1. Does the platform have explicit intelligence requirements, with a priority and an owner, that a fire can be checked against? Or do the profile, the threat model and the inclusion gate each hold a part?
2. Does the threat model steer collection, or does it only describe what collection found?
3. Can a reader see which requirement an entry answers?
4. What would a fire do differently if the profile changed tomorrow, and how long would the change take to show?

## Where to look

- `config/org-profile.yaml`, `tools/compose_prompts.py`, the ORG-PROFILE blocks in `prompts/cti-run.md`.
- `threat-model/` (`requirements/`, `scenarios/`, `events/`), `state/threat_model.json`, `python3 tools/threat_model.py digest` and `tasks`, `tools/plan_sweep.py`, `tools/scope_rules.py`.
- The inclusion gate: `python3 tools/prompt_section.py cti-run --list`, then the section that holds PD-11.
- Decision records 0005, 0017, 0029, 0030, 0031, 0034, 0041.
- Entry frontmatter (`docs/pipeline.md`, grep for the field that links an entry to a threat-model record) and how the site shows it (`site/threat_landscape.py`).

## Method hints

- For question 2, measure. Take the fires since 2026-12-01: for each threat-model question or task the sweep plan printed (`work/<run-id>/` plan files), did a sub-agent search it, did it produce a candidate, did it produce an entry? Then the reverse: what share of entries answer a threat-model record, and what share of threat-model records were written after the entry they describe? Say which direction the arrows run.
- For question 4, run the filled fixture profile (`tools/fixtures/filled-profile.yaml`) through the composing and planning tools in a scratch root and diff what a fire would be told against the shipped profile. Count the lines of the fire's instructions that change. Name what stays the same although the organization differs.
- Check each requirement record for: a priority, an owner, a review date, a link to the entries that answered it, and a way for a fire to be checked against it afterwards.
