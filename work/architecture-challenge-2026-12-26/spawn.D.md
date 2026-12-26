# Lane D: analysis and tradecraft

Read `work/architecture-challenge-2026-12-26/spawn.common.md` first. Your report file is `work/architecture-challenge-2026-12-26/lanes/D.md`.

## Standard

The Admiralty system for source reliability and information credibility (a public statement of the 6x6 scale, for example in NATO or UK doctrine or FIRST's CTI material), the analytic standards of ICD 203 and the sourcing standard of ICD 206 (both public on dni.gov), and a probability yardstick for words of likelihood (the UK PHIA yardstick or the ICD 203 table). Read the source texts.

## Questions

1. Does an entry keep apart what a source states, what the platform infers and what nobody knows? Sample 20 entries and mark each sentence.
2. Are the words of likelihood used the same way in every entry, and would two readers read the same probability?
3. Do the Admiralty ratings spread over the scale, or do nearly all entries carry the same two values? If they do not discriminate, what would?
4. Is an alternative explanation named where the evidence allows one? Is an attribution carried with its confidence and its source?
5. Does the two-source rule with its exceptions catch errors, or does it mainly delay single-source facts that were true? Count both from the corrections on file.

## Where to look

- Entries: `entries/YYYY-MM-DD/*.md`. Sample 20 non-legacy entries since 2026-11-15 with a fixed seed, mixed across kinds and priorities. Composition rules: `prompts/cti-run.md` Phase 4 (`python3 tools/prompt_section.py cti-run --list`).
- Admiralty: count the `classification` values over all entries and over entries since 2026-11-01 (a short script over the frontmatter). Rules for the rating: grep `reliability` in `prompts/cti-run.md`, `config/org-profile.yaml`, `docs/pipeline.md`. Decision record 0010. `work/source-admiralty-2026-07-05/` holds an earlier study.
- Likelihood words: grep the entry bodies for likely, probably, possibly, may, might, could, suspected, assessed, appears, believed, and count. Is any yardstick defined in the prompts?
- Attribution: entries with an actor entity. `entities/registry.yaml` relations and their types (decision record 0011).
- Two-source rule: decision record 0002 and its carve-outs in the prompts. Corrections: every `updates[]` record of type `correction` in the store. For each: was the wrong claim carried by one source or two, and did the rule apply to it? The other side: items the fires held or dropped as single-source (grep the work folders and run records for single-source holds since 2026-11-15), and whether they later proved true.

## Method hints

- For question 1, mark every sentence of the body as S (a named source states it), I (the platform infers it, marked as inference), U (stated as unknown), or X (cannot tell which). The share of X is the number. Give five example sentences of X with `path:line`.
- For question 3, also test whether the rating varies with anything a reader cares about (for example whether entries later corrected had a lower rating before the correction).
