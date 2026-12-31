# Lane w7-docs: README and documentation in two layers

Base: `80e9e8892` (v4.169). Nothing committed. Skills used: `engineering:documentation`, `design:ux-copy`.

## Must be merged together with a site change

`docs/README.md` breaks the present site build. `site/build.py` treats every `README.md` under `docs/` as the list of the decision records. So it writes the index to `/about/docs/` under the title "Decision records" and links `/about/docs/README/`, which it never writes. Result on this tree without the change: one self-check warning (a publish stops on it), five failures in `site/test_build.py`, and `check_run.py --all` fails in three suites (`site/test_build.py`, `test_filled_profile.py`, `test_fork_sync.py`), all for this reason. I did not touch `site/build.py`. This change fixes all of it:

```diff
@@ _remap_repo_link
-    if rp.rstrip("/") in ("docs", "prompts"):   # their lists are parts of the page About
-        return prefix + "about/#" + rp.rstrip("/")
+    if rp == "docs/README.md" or rp.rstrip("/") in ("docs", "prompts"):   # their lists are parts of the page About
+        return prefix + "about/#" + rp.split("/")[0]
@@ main(), /about/**
-    docs_files = sorted(docs_dir.glob("*.md"))
+    docs_files = sorted(p for p in docs_dir.glob("*.md") if p.stem != "README")   # the index: /about/ is its page
```

Tested on a scratch copy with these documents: the build has no warning, `site/test_build.py` passes, `tools/test_fork_sync.py` 29 of 29, and `check_run.py --all` ends with 0 warnings and 0 failures. The site then does not show the index. A link to it leads to the list of documents on `/about/`.

## Lines before and after

| File | Before | After |
|---|---|---|
| `README.md` | 199 | 60 |
| `docs/README.md` | new | 66 |
| `docs/architecture.md` | 447 | 651 |
| `docs/routines.md` | 128 | 95 |
| `docs/pipeline.md` | 1959 | 1958 |
| `docs/customization.md` | 347 | 349 |
| `docs/operating.md` | 367 | 368 |
| `docs/analytics.md` | 74 | 72 |
| `docs/private-deployment.md` | 264 | 264 |
| `docs/vulnerability-layer.md` | 544 | 544 |
| `docs/vulnerability-rules.md` | 251 | 251 |
| `site/README.md` | 582 | 588 |
| `runs/README.md` | 33 | 33 |

Read and left as they are: `docs/goals.md`, `docs/operator-patches.md`, `docs/security.md`, `SECURITY.md`, `intel/README.md`, `threat-model/README.md`, `entries/README.md`, `entities/README.md`, `attack/README.md`, `docs/deploy-examples/README.md`.

## What moved where

| From the old README | Now in |
|---|---|
| How a run works, phases, agents, gates | `docs/architecture.md`, "One intel run, step by step" and "The files of one run" (new) |
| The audit, the vulnerability stream, publishing | `docs/architecture.md`, a section each (new) |
| Life of a source record | `docs/architecture.md`, "The source list maintains itself" (new, no other document had it) |
| Repository layout, tools | `docs/architecture.md`, "Every directory" and "Tools" |
| Feeds and data files, reader functions | `site/README.md` |
| Setup and operation | `docs/operating.md`, `docs/private-deployment.md` |

## Untrue statements corrected

1. `docs/private-deployment.md`: `README.md` "becomes the `/about/` page". The site does not render it.
2. `docs/vulnerability-layer.md`: `/stream/` and `/cves/` "lead there". The site has no redirect.
3. `docs/customization.md`: `charts:` sets the palettes of Operations and Trends, and about 25 theme tokens work. No code of the site reads `charts.*`, `logo.footer_mark` or `logo.footer_mark_text`, and the stylesheet uses 12 colors, two fonts, `radius` and `topbar_h`. The storage key `cti.briefs.theme` does not exist either.
4. `docs/pipeline.md`: windows of 6 and 12 hours on the live page, the parts "Rule out" and "Details" of a finding page, the run notes on the day pages, the sections per kind on the pages (they group only the daily feed now), and the description of the ATT&CK page. `runs/README.md` had the day page notes too.
5. `docs/operating.md`: the description of the Operations dashboard, and the words `residuals` and `cap-breach` on it.
6. `docs/architecture.md`: four workflows (there are five), index pages for regions and sectors, `/about/` made from the README. Missing were seven parts of `site/`, `SECURITY.md`, `.gitignore` and the issue forms.
7. `docs/routines.md`: the retired second verifier, version history, no line for `prompts/architecture-challenge.md`.
8. `site/README.md`: eight sector feeds (one is configured), the README on `/about/`. Missing were three page scripts, four modules, the run pages and the icons.

One anchor in `docs/vulnerability-layer.md` worked on the site and not on GitHub. I renamed its heading.

## For the commander

- `site/build.py`: the change above. Its docstring also says that `README.md` is rendered under `/about/`.
- `config/fork-manifest.yaml`, the reason for `README.md`: "is its /about/ page" is no longer true.
- `site/branding/README.md`: the row for `logo.footer_mark` describes a mark that no page shows.
- `config/branding.yaml`: `charts:`, `footer_mark`, `footer_mark_text`, `footer_lede` and ten theme names have no effect. Remove them or keep them for old instances: your decision.
- `CLAUDE.md`: I found no untrue sentence in the version on this branch. An optional pointer to `docs/README.md` would help.

## Checks

| Check | Result |
|---|---|
| `site/build.py` on this tree | builds, one warning, the one above |
| `site/build.py`, `site/test_build.py` with the change, scratch copy | no warning, all tests pass |
| `tools/test_prompt_commands.py -v` | 8 of 8. It parses the commands quoted in the documents too (33 of its lines are theirs) |
| `--help` of the tools those 33 lines name | 9 of 9 |
| `tools/fork_sync.py check`, `tools/adr.py check` | ok, 81 records without a problem |
| Relative links and anchors, own script | 397, none broken |
| Em dash and semicolon in added lines, outside code | none |
| `tools/check_run.py --all` on this tree | exit 1, the three suites named at the top |
| `tools/check_run.py --all` with the change, scratch copy | exit 0: 35 pass, 0 warn, 0 fail, 16 acknowledged |

The sandbox refused `api.github.com` (star count of the build) and `www.google.com` (a test). I did not try another way.

## Not checked

- No page was looked at in a browser, and no external link was opened.
- The commands were parsed, or run with `--help`. I did not run them for real, except the checks above, `vuln.py rules` and `vuln.py watch --paths`.
- `docs/pipeline.md`: I read all of it and compared the reader-facing parts with the built pages. I did not check every rule against the code of the gate.
- Older sentences that I did not change keep their em dashes and semicolons, most of them in `docs/pipeline.md`.
- What claude.ai and GitHub do outside the repository rests on the existing documents.

Confidence: high for the README, the index and the corrections listed. Medium that `docs/pipeline.md` holds no other outdated sentence.
