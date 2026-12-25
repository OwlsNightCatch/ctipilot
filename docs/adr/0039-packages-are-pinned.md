# 0039. Container packages are pinned and refreshed only at a review

- **Status:** accepted
- **Date:** 2026-12-25
- **Deciders:** session_01L6RbRT2QeEauGKTr7kDpoJ (platform review)

## Context

Every fire starts in a fresh container, and a hook installed the extractor and the YAML parser without versions. Any release of 14 packages would have reached the next fire untested, next to the keys and the push credential. A changed extractor also changes the text that every quote check reads.

## Decision

`tools/requirements.txt` pins all 14 packages to versions that passed the extraction tests on a fresh install. The hook installs them only when an import is missing. A pin is raised deliberately at a platform review, never by a fire. If the pinned install fails, the hook prints one warning and installs without pins.

## Consequences

Two fires in the same week read a page the same way. Updates, security fixes included, wait for a review, so somebody must do it. The fallback keeps a fire running and gives up the pin for that container. The pins fix versions, not file contents, because no hashes are checked.

## Alternatives rejected

- No versions: this was the state before.
- Fail when the pinned install fails: a missing run is worse than an unpinned one.
- Install with hashes: left for later.

## Reopen when

Proposed: when the warning shows up in two fires, or a security fix in one of these packages cannot wait for a review.

## Links

CHANGELOG 4.158 · `tools/requirements.txt` · `.claude/hooks/setup-deps.sh` · `tools/test_fetch_source_extract.py` · `work/platform-review-2026-12-25/wave2/D2.md`
