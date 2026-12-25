# Owner P: prompts and docs (phase B)

Read `work/platform-review-2026-12-25/wave2/common.md`. Your exclusive files: `prompts/*.md` except `prompts/CHANGELOG.md` and the version banners, `.claude/agents/*.md`, `.claude/rules/prompt-editing.md`, `docs/pipeline.md`, `docs/architecture.md`, `docs/operating.md`, `docs/routines.md`, `README.md`. Report to `wave2/P.md`.

Apply the requests addressed to P in the "Requests" sections of `wave2/T.md`, `C2.md`, `F.md`, `A2.md`, `Q.md`, `N.md` and `I.md` (idea 1 and the hygiene items H1, H3 to H8, H10, H11 marked for P). The commander's rulings in `wave2/rulings.md` override any request. Read that file first.

How to apply them:
- You are the editor of text that every fire re-reads. A request gives you intent. You write the fewest words that carry it, in the place where the reader acts on it, and you remove the text it replaces. Report the byte size of each prompt before and after. `prompts/cti-run.md` must not grow by more than 2,500 bytes in total and `prompts/quality-audit.md` by more than 2,500: cut elsewhere if you need room, and say what you cut.
- Every command line you write must be one the tool accepts now: run it with `--help` or read its parser. `python3 tools/test_prompt_commands.py` must pass.
- Rename "threat map" to "threat model" everywhere in your files, with the new commands and file names from `wave2/T.md`.
- Cadence: no sentence in your files may assume one fire a day. Fix the ones `wave2/C2.md` lists and any other you meet.
- Hard invariants keep their strength. PD-11 is not widened: a threat model match, a requirement or an event is an argument, never an automatic pass.
- Never hand-edit an ORG-PROFILE managed block. Run `python3 tools/compose_prompts.py --check` at the end.
- No em dash and no semicolon in text you add.

Return at most 25 lines: per source report the requests applied, changed or declined with the reason, the byte table, and the checks.
