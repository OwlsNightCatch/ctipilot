# Cold review of v4.159 (reviewer B: the site and the computed vulnerability layer)

Repo root `/home/user/ctipilot`. An uncommitted change (v4.159) is in the working tree, on top of commit `fe1231d3`. You have not seen its making. You edit nothing except your report `work/platform-review-2026-12-25/wave3/R5.md`, screenshots under `work/platform-review-2026-12-25/wave3/shots/review/` (at most eight, PNG, each under 500 KB) and scratch under `/tmp`, which you delete. Run every command that starts git or the network under `timeout`, never run two builds or suites at once, blank the reader keys (`JINA_API_KEYS= JINA_API_KEY=`), do not run `python3 tools/check_run.py --all` with link checks.

## Part 1: the site

The operator's words (in `work/platform-review-2026-12-25/wave3/common.md`): updates get as much attention as new entries, not all updates are relevant, the most relevant must be on top, the UI must be intuitive, no walls of text, keep all functions. The decisions: `wave3/rulings.md`. The owner's report: `wave3/S3.md`.

Build the site once (`python3 site/build.py`) and serve the output locally (`python3 -m http.server` from the build output directory, on a free port, stopped afterwards). Use the installed Playwright with Chromium (`require('playwright')` works from any directory, do not install anything). As a responder at the start of a shift, at 1440 and at 390 pixels wide:
1. The landing page at 24 hours and 7 days: what is on the first screen, is the most urgent thing first, how many screens in all, can you tell a new finding from a changed one from a quiet change, are the tasks one click away, does every filter work, does the window switch work, does search work.
2. Five entry pages (a critical one with updates, a high one, a routine one, a legacy entry from before October, one with no actions): what you see first, whether "what to do" is above the fold, whether folded parts open by mouse and by keyboard, whether sources are reachable, whether anything of the old page is missing (compare against the same page built from `HEAD` in a `git worktree` under `/tmp`: list every element of the old page and where it is now).
3. The changes page, a CVE page, a product page, an entity page, the threat model page, the graph, the ATT&CK view, the feeds and exports under `data/`: each loads, has no console error, no broken internal link (crawl all internal links of twenty pages), and `data/briefbook.json` still has every field it had at `HEAD`.
4. Accessibility basics: heading order, visible focus, contrast of the smallest text, the folds are operable by keyboard, colour is not the only signal, nothing depends on hover.
5. With JavaScript disabled: is the content readable.
Take the screenshots that show a defect or prove a claim.

## Part 2: the computed vulnerability layer (step one, tools only)

Background: `work/platform-review-2026-12-25/wave4/rulings.md`, the design `wave4/V3.md` parts C to E, the owner's report `wave4/V4.md`, `docs/vulnerability-layer.md`, records `docs/adr/0044` and `0045`.
1. **A wrong "not affected" is the failure that matters most.** Read the engine. Then attack it with 25 cases of your own in a scratch script (real CVE records fetched from the CVE list if the network allows, else hand-built in the record format): version schemes with letters, build suffixes, year style, a product on two branches, a range with no lower bound, `lessThan` against `lessThanOrEqual`, a "default status affected" record with unaffected versions listed, a record that names a platform, an empty versions list, a product that the naming table maps to two vendor strings. Every case where the engine says "not affected" and you cannot prove it from the record is a blocker.
2. **Fail closed:** make each source unreachable in turn (a wrong address through an environment override or a patched function) and confirm the rows become cannot tell with the reason, never not affected, and that no command hangs (a timeout exists and kills the process group).
3. **Nothing leaves:** read every network call. Is any product name, version or organization value in a request path, query, header or body. Is a key ever printed or written.
4. **The empty profile:** every command exits 0 and says no product is configured. `python3 tools/compose_prompts.py --check` passes and no composed prompt byte changed against `HEAD` for the empty profile. The commented example in `config/org-profile.yaml` parses. The shipped profile and `config/product-names.yaml` hold no organization value.
5. **A filled profile:** in a scratch copy under `/tmp` with the made-up estate of the owner's live proof, run `update`, `show`, `explain` and `check`. Is the output something an analyst can act on in a minute. Is every answer explained with its evidence. Are the holes shown.
6. **The naming table:** take ten rows and check the vendor and product strings against real CVE records.

Report `wave3/R5.md`: blocker, major, minor with path:line or page and viewport, evidence, proposed fix, then what you checked and found sound. Return at most 18 lines. English, no em dashes, no semicolons.
