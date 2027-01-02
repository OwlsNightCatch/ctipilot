---
name: operator-directive-2027-01-02-upstream-review
description: 'Open before touching fork_sync, upstream_review or a rule for an instance: it only reads upstream, nothing merges, nothing goes back'
type: feedback
---

# The order of 2027-01-02: an instance reads upstream, and nothing goes back

## Order

2027-01-02: "As the local fork the audits will also develop the scripts and connectors further. [...] Tell the audit to check this repo and implement locally any improvements that upstream were implemented, even when this means that their git history diverges and they are separate projects. Only tell the audit prompt this, when it is configured as upstream repo in the config. [...] Never the other way round it is only allowed to read upstream but never push or comment or add something to the upstream. It should be a readonly tool of this repo that checks what changed that is not intel or run records and implements this locally. [...] The local setup may have even more improvements but they should not be added here. Clean up anything legacy."

## How to apply

- Never bring back a merge or a `pull`, and never write a text, a tool or a report line that proposes sending something upstream. That includes a "suggestion for upstream" in a retrospective.
- A git call on upstream goes through `Upstream.git` of `tools/upstream_review.py` only, with a command and options from its lists. A new one needs a reason, and the tests that nothing can write to upstream must still pass.
- Keep the tool fail-closed about what it shows and writes. The first build showed a path that upstream's manifest had no line for, and let `take` write a git hook from a crafted tree. A cold review found both before the change reached the main branch.
- The audit's duty is composed from `upstream_url` of `config/instance.yaml`, never static prompt text. In this repository the block is one comment line.
- Not proven as of 2027-01-02: no instance has run the review, and no hosted routine has fetched a second repository.

## Recorded elsewhere

- [0092](../../docs/adr/0092-an-instance-reads-upstream-and-builds-what-fits-nothing.md): the decision, what it replaces (0036), the limits that stay.
