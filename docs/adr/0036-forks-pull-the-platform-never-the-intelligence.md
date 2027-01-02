# 0036. A fork pulls the platform, never the intelligence

- **Status:** superseded by 0091
- **Date:** 2026-12-25
- **Deciders:** operator (request), session_01L6RbRT2QeEauGKTr7kDpoJ (design)

## Context

An organization should run its own copy with its own profile, workflows and publishing, and still receive improvements from here. The operator ruled that the threat intelligence of this repository must not flow into it. The old guide told a fork to run `git merge upstream/main`. That brings every entry and run record, and each later merge fights over the ones the fork deleted.

## Decision

`config/fork-manifest.yaml` puts every path in one of three classes. `platform` flows down. `instance` belongs to the fork and is never touched: entries, runs, registry, audits, threat model records, operator orders in memory. `shared` holds both, with a stated way to keep them apart: a new config key arrives empty (a true, false or number arrives as set here and is shown), and a source record keeps its own reading history. A fixed list in the tool keeps the content folders closed, whatever the manifest says. `tools/fork_sync.py pull` compares three versions of each platform file (last pull, upstream, fork) and writes the result on a branch. It then runs the suites, the gate and the site build, and stops before the commit. The fork's own state stands in `config/instance.yaml`, which exists only downstream. `init` empties a fresh copy and refuses when it would delete the fork's own content. `init --adopt` turns an existing fork into an instance and deletes nothing. `check` judges each pull by the manifest and `own_paths` it ran under. How a fire confirms publication is a setting: `deployment.confirm` is `site`, `main` or `none`, and `deployment.main_branch` names the branch. Pushing only a feature branch holds in every mode. Nothing filters what the fork's site shows, so the fork hosts it where its readers may see it ([0041](0041-the-threat-model-shows-everything.md)).

## Consequences

A fork can keep local prompt edits and still pull. In the scratch test they merged beside upstream's edit, the organization's entry stayed byte-identical, and no upstream entry arrived. A new path here needs a line in the manifest, or the gate fails, and the check adds 16 to 27 seconds. A new config key must mean the default when it is empty. Workflow files are reported and applied by a person. `init`, `status` and `pull` also ran against the real GitHub address on a throwaway clone, the pull without its gate run. The GitLab and rsync examples are untested.

## Alternatives rejected

- `git merge` with merge drivers: it carries the entries and the whole history.
- A shallow fetch into the fork's own repository: it damages the fork's history.
- A package or a submodule: the platform is prompts, docs and config at fixed paths, not a library.
- Instance state inside the manifest: the manifest would then conflict on every pull.
- A mode named `main-only`: that is already a publish status that means "the site never confirmed".

## Reopen when

A fork needs content from several upstreams, or a host without partial fetch makes the side repository too large.

## Links

CHANGELOG 4.158 · `tools/fork_sync.py` · `docs/private-deployment.md` · `docs/customization.md` · `work/platform-review-2026-12-25/wave2/F.md` · [0003](0003-feature-branch-and-auto-merge.md) · [0005](0005-organization-profile-composed-into-prompts.md)
