# F: the downstream fork model

State: the tool, the manifest, the tests and the docs are done in the real tree. The deployment settings and two site test fixes are patches in this folder, because the files belong to others. **`docs/private-deployment.md` and `docs/customization.md` already describe the patched state** (`deployment.main_branch`, `deployment.confirm`). If `F.deployment.patch` is not applied, section 4 of the first and two bullets of the second must go.

## Design

**1. Three classes, one manifest.** `config/fork-manifest.yaml` calls every path `platform`, `instance` or `shared`. A shared path names how its two parts are kept apart. The longest matching line wins.

| Hard case | Decision | Why |
|---|---|---|
| `sources/sources.json` | shared, per source and field | A repaired feed helps everyone. When it was last read is true for one deployment only |
| `config/*.yaml` | shared, the instance's text is the base, only new keys arrive, emptied | A new feature needs its key. Upstream's values describe another organization |
| ORG-PROFILE blocks | rendered, never merged | They come from the instance's own profile |
| CHANGELOG and banner | platform, arrive together | The gate compares them. A local prompt edit needs no bump |
| `CLAUDE.md` | platform, extended through `.claude/rules/instance-*.md` | Tools and prompts rely on it |
| `README.md` | instance | It is one deployment's `/about/` page |
| `.claude/memory/` | lessons flow, operator orders and `decision-*` do not | One operator's orders do not bind another |
| `.claude/settings.json` | shared, by key, lists as a union | Hooks are platform, model and effort are the instance's choice |
| `.github/workflows/` | reported, applied by a person | A session token cannot push them |
| `docs/adr/`, `docs/measurements/` | platform | They explain the platform. An instance's own records go to `docs/decisions/`, so numbers never clash |
| `docs/audits/`, `entities/registry.yaml` | instance | Audits judge one store. Every relation names one of its entries |

**2. A pull is not a git merge.** It compares three versions of each platform file: at the last pull, upstream's and the instance's. Upstream is fetched without file contents into `.git/fork-upstream.git`, and only needed contents are read.
- Rejected, `git merge upstream/main` with merge drivers: it brings upstream's entries and full history, and every later merge fights over the deleted entries.
- Rejected, a shallow fetch into the instance's own repository: it grafts the instance's history.
- Rejected, a package or a submodule: the platform is prompts, docs and config at fixed paths, not a library.

**3. The instance's state stands in `config/instance.yaml`, not in the manifest.** This departs from the brief. The manifest then stays pure platform and never conflicts. The file exists only downstream, so its presence marks an instance. It holds the upstream address, the last pulled commit and `own_paths`.

**4. A pull stops before the commit.** It works on a `claude/upstream-<sha>` branch, refuses a dirty tree, runs the composer, every suite, the gate and the site build, then prints the commit commands. A conflict ends it with exit 1 before any test. If upstream changed `fork_sync.py`, the newer version runs.

**5. How a fire confirms publication is one setting.** `deployment.confirm` is `site`, `main` or `none`. Empty means `site` with a `site_url` and `main` without, which is today's behaviour. I named it `main` and not `main-only`, because `main-only` is already a `publish_status` that means the site never confirmed. Feature-branch-only pushing is unchanged in every mode.

**Contract for future config keys:** an empty value must mean the default. An instance receives every new key empty.

**Reopen when** an instance needs its own content from several upstreams, or a host without partial fetch makes the side repository too large.

## What shipped

| File | What |
|---|---|
| `config/fork-manifest.yaml` | 46 lines of rules, 29,447 paths classified, 0 left over |
| `tools/fork_sync.py` | `init`, `status`, `pull`, `check`. Stdlib and git |
| `tools/test_fork_sync.py` | 12 tests, 16 to 27 s. `check` on the real tree runs here, so the gate fails on an unclassified path |
| `docs/private-deployment.md` | rewritten: copy, init, personalize, confirm, publish, run, pull, extension points |
| `docs/customization.md` | fork part rewritten. The attack surface and exclusion recipes are untouched |
| `docs/deploy-examples/` | another host from GitHub, and GitLab as the non-GitHub CI. The GitLab merge script ran in scratch and merged a branch. The rsync workflow and the GitLab Pages job were only parsed |
| `wave2/F.deployment.patch` | item 4, ready to apply |
| `wave2/F.site-tests.patch` | two site test fixes, ready to apply |

### The test for real

Scratch repositories under `/tmp/F2`, outside the tree, because 29,000 untracked files would have reached every tool that lists files. Upstream was a bare repository made from the v4.157 tree. The instance was named "Example Bank AG", had one real December entry copied in as its own, and one local prompt edit.

| Asked | Result |
|---|---|
| tool and prompt arrived | yes, 18 files, v4.157 to v4.158 |
| new profile key arrived empty, local values kept | yes. Upstream's `contact: "Swiss Desk"` arrived as `contact: ""`, the bank's name stayed |
| local prompt edit | merged beside upstream's edit of the same file |
| upstream's entry | not in the tree, and its content is in neither repository of the instance |
| local entry | byte-identical |
| gate | every suite, `check_run.py --all` and the site build pass, exit 0, 70 s |
| changed workflow | reported, not written |
| same line changed on both sides | named, both versions between markers, exit 1 |
| `check` after the commit, second `pull` | ok, "nothing new" |

The passing gate had two test fixes in the scratch upstream: `F.site-tests.patch`, and the old `test_threat_map.py` test that needs a filled store was cut out. T has since replaced that test.

### An empty store

- `init --apply`, `check_run.py --all` and `site/build.py` pass. `test_an_empty_store_builds_and_passes` keeps it so. It leaves out the test suites and the link check.
- I also ran every suite in an emptied copy of today's working tree with `F.site-tests.patch` applied. All pass, T's and C's new ones included.
- 19 commands a first fire uses (`run_record init`, coverage lookup, state digest, threat map, retro digest and others) exit 0 on it.
- One defect found and fixed: an empty registry written as `entities: []` broke at the first `sync_products.py`, which appends below that line. `init` now writes `entities:`.

| Remaining failure without the patch | Where |
|---|---|
| test demands that `config/branding.yaml` equals upstream's defaults | `site/test_build.py:1719-1723` |
| `KeyError feed-public-sector.xml` when the instance has no sector feeds | `site/test_build.py:1299` |
| test expects no third party in the CSP with analytics off, but the code always allows `api.github.com` | `site/test_build.py:1610`, `site/build.py:1793-1806` |

## Requests

**K and C and the commander: apply `F.deployment.patch`** (`git apply`, checked against the working tree after C's edit of `run_record.py`). It covers `check_run.py`, `entry_record.py`, `publish_run.py` with its test (K), `run_record.py` with its test (C), `compose_prompts.py` and two empty keys in `config/org-profile.yaml` (no owner). Suites in scratch: run_record 26/26, publish_run 15/15, entry_record 23/23, check_run 59/59, compose selftest passes. No prompt byte changes upstream.

| Mode | `run_record.py publish` | `publish_run.py push` |
|---|---|---|
| `site` | as today: polls the main branch, then the site. `ok`, `main-only` or `pending` | as today |
| `main` | polls the main branch only. `ok` or `pending` | as today |
| `none` | polls nothing, `ok` with the note "branch pushed, nothing polled (deployment.confirm: none)" | does not wait for an earlier merge |

`main_branch` replaces the literal `main` in the sync, in the refusal to push from it, and in the two checks that read `origin/main`. A name other than `main` adds one composed line to the prompts.

**S**
1. Apply `F.site-tests.patch`. In an instance the site tests then use a fixture branding.
2. Let an empty `site.github_repo` mean "no GitHub link": no header badge, no `api.github.com` in the CSP, no build-time or client fetch (`site/build.py:1793`, `1968`, `2049`, `2198`, `6775`, `15084`, `15266`, `app.js:698`). Today an internal site can send its readers' browsers to GitHub. Afterwards drop the last sharp edge in `docs/private-deployment.md`.
3. No change to `site/build.py` is needed for the confirm modes.
4. New branding keys must accept `""`.

**T**: nothing open. Keep `threat-model/*/.gitkeep` and keep tolerating an absent `state/threat_model.json`.

**P**
1. `docs/pipeline.md:1105-1114`: `ok` means the configured confirmation succeeded, or none is configured. Same sentence at `prompts/cti-run.md:793`.
2. `docs/architecture.md:253` and `303`: the `deployment` block has three keys. Add `fork_sync.py` and the manifest to the map.
3. `docs/operating.md:129`: point to `docs/private-deployment.md` as the guide to an instance.
4. `prompts/cleanup-coordinator.md:143` names ctipilot.ch. Read the address from the profile.
5. Memory files that hold an operator's order are named `operator-directive*` or `decision-*`. Any other name flows to instances.

**Integration**
1. `CLAUDE.md` key commands: a row for `python3 tools/fork_sync.py {init | status | pull | check}` with `python3 tools/test_fork_sync.py`.
2. `CLAUDE.md` rule: "A new top-level path needs a line in `config/fork-manifest.yaml`. A new config key ships so that an empty value means the default."
3. `.claude/memory/customization-framework.md` still describes the fork as `git merge upstream/main`.
4. `config/branding.yaml` lines 11 to 15 and its `deployment visibility` remark are out of date.

**A**: one record "Instances pull the platform, never the intelligence" from the Design section, and one for `deployment.confirm` if you keep them apart.

## Open points

1. **The first real pull needs this work on upstream's `main`.** A copy made before that has no `fork_sync.py`. Recommendation: tell adopters to copy after this release.
2. **I tested against local repositories, not GitHub.** GitHub serves partial fetches, but `init` and `pull` against the real address have not run. Recommendation: one `init` dry run on a fresh clone after the merge.
3. **A hosted session may not reach upstream.** Its git access can be limited to its own repository. Recommendation: pull from an operator's machine, as the guide says.
4. **Fetching from a shallow upstream hangs** with this git version. Git calls now stop after 900 s with a message. Real upstreams are not shallow.
5. **A key added inside a list item of a config does not arrive.** Only mapping keys do. Recommendation: accept it, list items are the instance's values.
6. **`confirm: none` with slow human merges repeats research**, because a fire reads its window and its covered stories from the main branch. The guide warns. Recommendation: no code.
7. **The gate gets 16 to 27 s slower.** Recommendation: accept it, the empty-store test takes most of it.
8. **No signature check on what a pull brings.** The guide says to read the diff and offers `--ref`. Recommendation: enough for now.

## Follow-up on ruling 5

- An instance's decision records now stand under `docs/decisions/` in the manifest, both guides and the test. `docs/instance/` is gone, other local notes go through `own_paths`.
- `docs/adr/`, `docs/goals.md`, `tools/requirements.txt` and `.claude/rules/decision-records.md` were already platform through their folder lines, and `threat-model/` was already instance with a platform `README.md`. The test now pins all of them.

## Review round 1

| Finding | What changed | Pinned by |
|---|---|---|
| M1 | `check` judges a pull by the manifest of its own commit and the `own_paths` before it. Naming a path later changes nothing. A revert is no pull. A mixed pull fails until it is on `origin`'s main branch, then it is a note | `test_a_later_own_path_does_not_condemn_an_old_pull`, `test_a_mixed_pull_fails_until_it_is_on_the_main_branch` |
| M2 | `init` compares every file it would delete, empty or replace with the upstream commit, in the dry run too. One difference stops it with the full list. `init --adopt` writes `config/instance.yaml` and nothing else. The guide has the path for old forks, also for those without the tool | `test_init_refuses_to_delete...`, `test_adopt_keeps_everything...`, `test_a_fork_older_than_the_tool...` |
| minor 4 | the note shows a true, false or number that arrives as upstream set it, and the guide says so. The value itself still arrives: it is a setting of the feature, and an emptied number would break the parser | config merge test |
| minor 6 | both outer markers are searched | `test_half_solved_markers_are_found` |
| minor 7 | `pull` refuses when its branch holds commits HEAD lacks | `test_a_second_pull_never_moves...` |
| minor 8 | fixed list in the tool: `entries/`, `runs/`, `retros/`, `intel/`, `state/`, `threat-model/`, `entities/`, `work/`, `docs/audits/`. A manifest that opens one fails `check` and stops a pull. Only the folder's own `README.md` can flow | `test_no_manifest_opens_the_intelligence` |
| minor 9 | the advice is `git stash -u`. It takes the new files along and can be undone, so no list is needed | `test_the_printed_way_out...` |
| minor 10 | the memory index merges by linked file. A line both sides changed stays the instance's | `test_the_memory_index_merges...` |
| minor 11 | the last two parts of the address decide. A mirror with the same owner and name is refused as well, the way out is to remove `origin` during `init` | `test_every_address_of_upstream...` |
| minor 12 | removals run first. Own files in the way are a named conflict | `test_a_folder_becomes_a_file_and_back` |

- **Not mine:** M3, minors 1, 2, 3, 5 and 13.
- **Open point 2 is closed.** `init`, `init --adopt`, `status` and `pull` ran against the real GitHub address on a throwaway clone. The side repository is 3.5 MB.
- **Fixture for B1:** `tools/fixtures/filled-profile.yaml`, made-up values only. A test checks that it is valid and has every key of the shipped profile. `watchlist.products` and `watchlist.suppliers` are empty in it, because the composer refuses them beside a filled `attack_surface`. The interests row carries the watchlist value. The old `watchlist.products` case of B1 needs its own small variant.

## Open point for the next review: adopted content under another profile

- A fork that adopts existing entries and then changes `home_region` or its sectors fails `attack-mapping` in `check_run.py --all`, 6 entries with this store (B1). The exception for routine incidents reads the profile of today, not the one the entry was written under. A failure cannot be acknowledged, an entry cannot be removed, and a technique must not be invented. **No clean way exists** where the sources state no behavior.
- With a triage scheme added later, `org-triage` fails on every older vulnerability entry, over 350 here. The way out that exists: leave the scheme empty, or rate each entry through a changelog record of an audit.
- What stops: `--all`, so `fork_sync.py pull` prints no commit commands, the weekly audit cannot reach zero, and the merge job of the GitLab example refuses. A fire's own gate checks an old entry only when the fire updates it.
- Recommendation (owner of `check_run.py`): in an instance, report both as one note for entries older than the day the profile changed, and keep the failure for every newer entry. Needs a date the gate can read, such as a `profile_since` in `config/instance.yaml`.

## Review round 2 (R3, major 2: a shallow upstream started git without end)

**Cause.** The side repository let git fetch a missing object by itself. Behind a shallow boundary the parents exist nowhere, so each attempt started the next fetch. The 900 s limit stopped the first process only.

| Fix | Detail |
|---|---|
| Refusal | An upstream folder on this machine, as a path or `file://`, is checked with `git rev-parse --is-shallow-repository` before the first fetch. The message says how to get a full clone |
| Remote address | Nobody can ask a remote server whether it is shallow. With lazy fetching off, git rejects the branch ("shallow roots are not allowed") and exits 0 at once. The tool reads that line and gives the same message |
| No lazy fetch at all | `GIT_NO_LAZY_FETCH=1` stands on every call in the side repository, `blob()` included. R3 expected `blob()` to need lazy fetching. It does not any more: a missing content is requested by its id through `prefetch` |
| Process group | Every git call of the tool runs in its own group, `merge-file` too. A timeout, Ctrl-C, SIGTERM and SIGHUP end the whole group |
| Limits | 180 s for a fetch, 120 s for any other git command. A normal fetch takes seconds. 180 s leaves room for a server that cannot filter and sends all 110 MB |

- **Tests:** refusal before any fetch (a guard fails the test if a fetch starts), a shallow server behind an address the tool cannot look into, and a hanging git command whose grandchild must be dead. The second one first proves that this git obeys `GIT_NO_LAZY_FETCH` and skips otherwise. The test file runs its own git calls through the same runner with 60 s.
- **Against GitHub again:** `init --apply` and `pull --no-gate` ran on a throwaway clone with the new content path.
- **Left over:** a git too old to know `GIT_NO_LAZY_FETCH`, with a shallow remote server, could still loop until the 180 s limit ends the group. SIGKILL on the tool itself cannot be caught and leaves a running git command to finish alone.
- **Scratch not removed:** `/tmp/shallow-vOEuPC` and `/tmp/gh-gviOD7` in this container.
