# Wave 2, owner S: the site

> Ruling 13, at the end, replaces everything below that hides private records or a private attack surface.

## Design

- `/threat-model/` has five parts: organization, intelligence requirements, events, scenarios, landscape. A method section follows. Without records, each part says what it is for, who may add a record and where the file goes.
- **Private data is dropped once, before anything renders.** `load_threat_records()` keeps out records with `publish: false` and records that do not validate. The page and the JSON carry only the fields in `_RECORD_PUBLIC`. The landscape is built without a withheld surface, so no rank gives it away.
- **A record that names an item of a withheld surface stays off the site whole.** Cutting single words would leave text that still gives the item away. The build prints how many records this hides, without their names. A scenario that only lists such items in `services` or `suppliers` stays and loses those two fields.
- The id of a private record is cut from entries, run records and documents. Because of that, an `index.md` twin can differ from its source file.
- An empty `site.github_repo` removes the link, the star badge, the API permission in the CSP and the fetch. A link to a repository file without its own page then goes to `/about/`.

## What shipped

- Page, JSON at `data/threat-model.json`, navigation, `llms.txt`, `/feeds/`, `site/README.md`. `/threat-map/` redirects. `data/threat-map.json` is gone and has no redirect.
- Actions of an event or scenario show on this page only, never in the brief's Action Items.
- Landscape: all seven row kinds, a confidence column, the hit rate beside its share of other entries, and the weights (home region 2, sector 1.5) in the method text.
- Entry pages have an "Answers" group for published requirements. `validate_entry` accepts an optional `requirements` list.
- `F.site-tests.patch` is applied. `deployment.main_branch` is used in repository links.
- Coordinator's additions: `docs/adr/` and `docs/measurements/` now render under `/about/docs/`, and links between records stay on the site. `docs/goals.md` already rendered. `/about/docs/cost-and-quality-v4.26/` redirects to the moved note (`MOVED_DOCS`).
- Set T's follow-up: a folded case or answer now shows as its survivor.
- The threat model and hunt pages no longer show the placeholder date 2000-01-01 on an empty store.

## Checks

- `python3 site/test_build.py`: all pass. One test builds a small repository with private and invalid records, a private surface and no GitHub repository. It then reads every file written and finds none of the private values. It also checks that every link on the documentation pages resolves.
- `python3 site/build.py` on the full store: exit 0, no warning.
- An empty store (no entries, runs or entities) builds with exit 0 and no warning, checked on the final code.
- `test_lookup` 12, `test_threat_model` 34, `test_fork_sync` 12 passed.
- Chromium at 1280 and 390 px, with set T's records, without records, and with a made-up public surface: no sideways scroll, no duplicate id, no dead anchor. The wide tables scroll inside their own box. The entry page's "Answers" group was tested in HTML and not looked at.

## Requests

- **P and K:** a public text must not describe a private record. The site removes the id and cannot remove a description in an entry, run record or changelog summary. K could warn when a public text names the id of a `publish: false` record.
- **F:** in `docs/private-deployment.md` § Sharp edges, drop the line about `api.github.com` and say that an empty `github_repo` ends it. Say the same in the comment above `github_repo` in `config/branding.yaml`.
- **Integration:** no code under `site/`, `tools/`, `.claude/` or the workflows names `threat_map` any more, so `site/threat_map_model.py` and `tools/threat_map.py` can go. `.claude/memory/operator-directive-2026-12-25-threat-map.md` still names the old paths.
- **Operator:** `.github/workflows/deploy-site.yml` does not list `config/**`, `tools/**` or `threat-model/**` under `push.paths`. A direct push that changes only those does not rebuild the site. The auto-merge path is not affected.
- `C2.md`, `A2.md` and `N.md` ask nothing of S.

## Open points

1. `docs/adr/` is public on the site now. A fork with a public site and private decisions needs to know that.
2. `docs/audits/` still links to GitHub, or to `/about/` without a repository.

## Ruling 13: nothing is withheld

- Every withholding path is out of `site/build.py`: the field whitelist, the removal of private ids, the rule for records that name a surface item, the count of them, the cut in the documentation pages and the changed `index.md` twin. The site reads no `publish` key.
- The page and the JSON show the whole attack surface, the active scope exclusions with reason, match terms and review date, the standing interests, and every valid record. Records also show their search terms and change history. The landscape and the audit comparison always use the surface.
- Components are grouped by class, the internet-facing and most critical first, each with exposure, criticality, vendor and notes. Services say what they depend on. Suppliers say what they do.
- Without a surface or an exclusion, the page says what each is for and which block of `config/org-profile.yaml` an operator fills.
- An entry page shows every requirement id the entry names. An id without a record shows without a link.
- The page and the JSON show the actions of every event and scenario. An event before its lead window says from which day they apply, and an ended record says "Was to do". The fire's digest keeps its own timing. Only an invalid record is missing, because it cannot be rendered, and the build warns.
- The privacy test is replaced by its opposite: a small filled repository, with a legacy `publish: false` on the surface and on three records, is built, and all of it is on the page and in the JSON.
- Checks: `site/test_build.py` passes, the full `site/build.py` exits 0 without a warning. Looked at in Chromium at 1280 and 390 px with a made-up surface, and at 1280 px without one.

Requests:
- T has already removed `published_surface()`. Nothing is asked of T.
- **F:** say in the fork docs that the site shows everything configured, and host it where its readers may see it. A fork also publishes `/about/prompts/`, which carries the composed profile.
- The earlier requests to P and K about texts that name a private record are void.

## Review round 1

- **Answers of a request.** The page shows the answer that stands (`threat_records.current_answer`), and the newest search without a result when that is newer. A replaced or withdrawn answer stands only in the record's "History" fold: crossed out, with the day and the reason. A withdrawn answer leaves the request open, without an entry.
- **JSON.** `requirements[].answers` is gone. An RFI has `answer` (null when none stands), `searches[]` and `replaced_answers[]` with `replaced_at`, `withdrawn` and `reason`. The reason comes from the change record of the same moment. `llms.txt` and the file's own `_comment` say so.
- **Entry pages.** Only the entries of the standing answer show the request, plus every entry that names it itself.
- **Difference to set T's request:** T wanted one line without the wrong text. The coordinator asked for the replaced answer in the history, marked, so its text is there, crossed out.
- **R2 minor 13.** Without entries the page, the JSON (`as_of`, `landscape.as_of`, `hit_rate.since`, `off_map.since` are null) and the digest name no date. The digest shares `digest()` in `site/threat_landscape.py`, so one fix covers both.
- **Left for the owner of `tools/threat_model.py`:** `render()` (the `build` command) has its own title line and still prints 1970-01-01 on an empty store. Only an interactive session reads it.
- Checks: `site/test_build.py` passes with tests for each case, `test_threat_model` 41, `test_plan_sweep` 63, the full `site/build.py` exits 0 without a warning. The history fold was tested in HTML and not looked at in a browser.
