---
name: operator-directive-2027-01-02-upstream-review
description: An instance only reads upstream and builds what fits. Nothing merges and nothing is ever sent upstream. Open before touching fork_sync, upstream_review or the instance rules
metadata:
  type: project
---

# Operator directive 2027-01-02: an instance reads upstream, nothing goes back

The order, in the operator's words (2027-01-02):

> "As the local fork the audits will also develop the scripts and connectors further. [...] Tell the audit to check this repo and implement locally any improvements that upstream were implemented, even when this means that their git history diverges and they are separate projects. Only tell the audit prompt this, when it is configured as upstream repo in the config. [...] Never the other way round it is only allowed to read upstream but never push or comment or add something to the upstream. It should be a readonly tool of this repo that checks what changed that is not intel or run records and implements this locally. Also when there are improvements to the website or similar. [...] The local setup may have even more improvements but they should not be added here. Clean up anything legacy."

Decision record: `docs/adr/0091-an-instance-reads-upstream-and-builds-what-fits-nothing.md` (replaces 0036).

**Why:** an instance changes tools, prompts and the site through its own audits, so a merge with upstream stops on the first file both sides changed. Development happens upstream, and a copy still wants to see it.

**How to apply:**

- Never bring back a merge, a `pull` or anything that writes upstream's files over an instance's changed ones. `tools/upstream_review.py take` writes only a file the instance never changed.
- Never write a text, a tool or a report line that proposes sending something upstream: no push, branch, pull request, issue, comment, and no "suggestion for upstream" in a retrospective. What an instance builds beyond upstream stays there.
- Every git call on upstream goes through `Upstream.git` of `tools/upstream_review.py`: the command lists `READS` and `SETUP`, and per command the options in `OPTIONS`. A new command or option needs a reason, and `test_nothing_can_write_to_upstream` and `test_git_gets_no_option_that_is_not_listed` must still pass. The module imports no subprocess, socket or web client of its own.
- A path from upstream is data from outside. `unsafe()` refuses a name that leaves the folder or reaches git's own, and a path without a line in upstream's manifest is left out, never shown. Keep both fail-closed: the first build showed unclassified paths and a cold review found entries of upstream's past in the listing.
- The audit's duty is composed, never static prompt text: the block `upstream-review` of `prompts/quality-audit.md` comes from `upstream_url` in `config/instance.yaml`, which exists only in an instance. In this repository the block is one comment line. The address is never rendered, because prompts are shown on the site.
- What the review leaves out comes from `config/fork-manifest.yaml` only (class `instance`, and the `review` key of a shared path). Never a path list in the tool.
- An instance counts its own prompt versions and writes its own `prompts/CHANGELOG.md`. It writes no record under `docs/adr/`: its decisions go to `docs/decisions/`.
- Not proven as of 2027-01-02: no instance has run the review, and no hosted routine has fetched a second repository. Related: [[customization-framework]], [[build-session-traps]].
