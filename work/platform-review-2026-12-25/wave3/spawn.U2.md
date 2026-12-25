# Lane U2: entries cut to the essentials

Read `work/platform-review-2026-12-25/wave3/common.md`. Write your report to `wave3/U2.md`.

## Part 1: measure the text

For entries first published since 2026-10-01 (and separately the last 14 days): words per entry and per part (title, summary, main analysis, each labelled closing line, each update section), by kind and priority, with median and 90th percentile, and against the word bounds the prompts set today (`python3 tools/entry_record.py outline <entry-id>` prints paragraphs and the bound). How many sentences does a reader pass before the first thing they can act on. How much is said twice (summary against the first paragraph, the labelled lines against the body, an update section against the main analysis). Which sentences carry no claim a responder uses: background on the vendor or the actor, history, generic risk statements, hedges, restated advisory boilerplate, method narration. Use the verifier's claim ledgers of recent fires under `work/2026-12-2*/` (read-only) to see which sentences map to checked claims. Name the ten most common filler patterns with examples and counts.

Find where the length comes from: which rules in `prompts/cti-run.md` Phase 4, `prompts/entry-template.md` and the verifier's checks ask for text, which make the composer add sections, and which bounds are too loose or missing.

## Part 2: a content budget

Propose the shape of an entry that a responder reads in under a minute and that an automated triage agent can read field by field: what is a field and no longer prose, the order (the decision first), the budget in words per part by kind and priority, what never appears, how an update section is written (the change and its consequence, nothing restated), and when a longer treatment is allowed (the rare deep dive) and how it is kept out of the way. Prefer a few principles and a tool-enforced budget over many prose rules: say which gate check enforces each bound, from which version, and as WARN or FAIL. Give the prompt text to cut, not only text to add: the prompts must get shorter.

## Part 3: prove it loses nothing

Take ten entries of the last 14 days (two critical, three high, three notable, two routine, at least two with update sections). Rewrite each to your budget in your scratch directory (never in `entries/`). For each: words before and after, every claim you removed with the reason it is not needed for a decision, and a check that who is affected, how to tell, what to do, how to detect and what changed all survive. Put two before and after pairs whole in the report.

## Part 4: the entries that exist

About 1,300 entries exist and this review does not rewrite them. Propose how they stop being walls of text for the reader: what the site can do at render time with the structure they already have, and whether the weekly audit should shorten the entries still active in the live window through their changelogs (how many, the cost per entry, which first).

## Report

`wave3/U2.md`: the measurements, the filler patterns, the budget, the proof, the plan for existing entries, and "Requests": exact changes to the prompts (text to cut and text to add, with byte counts), to the gate and to `tools/entry_record.py`, and to the site, each with the reason. Return at most 25 lines.
