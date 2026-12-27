# Lane w2-s: the site side of Wave 2

Read `work/platform-review-2026-12-27/spawn.common.md`, then `work/platform-review-2026-12-27/contracts-w2.md` (whole), then `work/platform-review-2026-12-27/lanes/w2-design.md` sections A2, B2 and B4, then `work/platform-review-2026-12-27/review/pipeline.md` section "D8" (lines 208 to 216).

**Goal.** Build the site side of items 2.1 (the kind `outage`), 2.3 (what returns to the feed) and 2.7 (feedback links). A full redesign of the site follows in a later wave, so keep these changes small and in the site's present form. Do not restyle anything.

1. **2.1** as the contract says: taxonomy theme, `SKIP_KINDS`, STIX report type, hunt list, the label. Check the other exports (MISP, JSON, feeds, CSV) with a fixture outage and say what each prints.
2. **2.3** the site shows what a record's change line says and derives no return from a record without one. Learn the change kind `withdrawn` wherever change kinds are listed or labelled (`site/build.py`, `site/assets/js/brief.js`). Check what the feed and the changes page do with it.
3. **2.7** a feedback link in the footer and one on each entry page, as the contract says, hidden when `github_repo` is empty. No site-identity literal in `site/build.py`: the repository comes from `config/branding.yaml` through `site/branding_config.py`. The page's security policy is not loosened (a plain link needs no change to it). The link text follows `.claude/memory/ui-writing-style.md`.

**Scope.** Everything under `site/` except `site/content_model.py` (builder w2-g adds `outage` to `KINDS` there at this moment: use a fixture until it lands, then run the tests again). `config/branding.yaml` only if a key is missing.

**Checks.** `python3 site/test_build.py`. `python3 site/build.py` prints no warning (it takes minutes: run it once at the end with a long timeout, and give the size line). Playwright is installed globally, but neither Chromium nor WebKit starts inside this sandbox (a launch fails or hangs for three minutes). If the browser check inside the tests fails or hangs for that reason, say so and do not try to fix it: the commander runs the browser check outside the sandbox.

**Skills.** `engineering:testing-strategy` before you write tests. `design:ux-copy` for the two link texts and the outage label. `engineering:debug` on a failing test.

**Output.** `lanes/w2-s.md`, return as the common brief says.
