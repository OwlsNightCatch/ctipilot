# Lane w1-f: stale documents (item 1.6)

## Changed

| File | Change |
|---|---|
| `docs/operator-patches.md` | Only item 4 (reader key) is open. Items 1, 2, 3, 5, 6 are in "Closed" as applied on 2026-12-27, item 7 as answered with no. Applied sections and the dated test notes removed |
| `docs/architecture.md` | Workflow table: `source-health.yml` removed, `fire-watch.yml` and `cve-watch.yml` added, deploy triggers corrected |
| `docs/operating.md` | Source check is fire-only, CVE watch is a running workflow, new "Fire watch" subsection (took over threshold and pause advice), deploy paths, patch links removed |
| `docs/vulnerability-layer.md` | CVE watch is a workflow with its hours |
| `docs/private-deployment.md` | No patch waits |
| `site/README.md` | Deploy triggers |
| `README.md` (root, one cell) | `.github/workflows/` row no longer says "source check" |

## Proof

    grep -rnE "source-health\.yml|[Ww]eekly source|patch [0-9]|[Ww]aiting patch|once you apply|operator adds the workflow|is applied:|wait as patches|does not deploy" docs README.md site/README.md --exclude-dir=adr --exclude-dir=audits
    docs/operator-patches.md:57:| 6. Remove the weekly source check | Applied on 2026-12-27. Every intel fire does the check |

    ls .github/workflows
    auto-merge-claude.yml  compose-profile.yml  cve-watch.yml  deploy-site.yml  fire-watch.yml

All relative links in `docs/operator-patches.md` resolve to existing files. No test or build was run (docs only).

## Stale outside my scope

1. `tools/check_run.py:561`: `warn("json-parse", f"{rel} not present (created by the weekly source-health action)")`. Suggest: `(written by the source check of a fire)`.
2. `.github/workflows/cve-watch.yml:11-12` (comment): "It pushes to `main` with the job's own token, like source-health.yml." Only the operator can change it. Cosmetic.
3. `.claude/memory/operator-directive-2026-12-26-cve-history-and-advisories.md:28`: "The run between fires is a command and a patch. `python3 tools/vuln.py watch` exists, its workflow is one of the patches in `docs/operator-patches.md`, which only the operator applies (0052). No fire depends on it." Its sibling `...2026-12-27-stream-scope-site.md:52` already records that it was applied.

Skill used: engineering:documentation.
