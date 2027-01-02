---
paths:
  - "prompts/**"
  - "tools/**"
  - "config/**"
  - "site/**"
  - "docs/**"
---

# Decision records

- `docs/goals.md` says what the platform is for. `docs/adr/README.md` lists the decisions that shape it.
- Before you change something a record covers, read the record: its reason, the alternatives it rejected and its reopen condition. A rejected alternative needs new evidence, not a new argument.
- A change that creates or reverses such a decision writes a new record in the same commit: `python3 tools/adr.py new "<title>"`, with `--supersedes NNNN` when it replaces one, or `--amends NNNN` when it changes a part and the rest stays in force. Then run `python3 tools/adr.py index` and `python3 tools/adr.py check`.
- **In an instance** (`config/instance.yaml` exists), `docs/adr/` holds upstream's records, taken as they are when the audit reviews upstream (`python3 tools/upstream_review.py take <path>`). Write the instance's own decisions with `--dir docs/decisions` on all three commands, and never a file under `docs/adr/`.
- Never rewrite an accepted record. Only its status line changes.
- A record that weakens a hard invariant or reverses an operator decision stays `proposed` until the operator accepts it.
- Wording, a bug fix or a tuned number needs no record. `prompts/CHANGELOG.md` is enough.
- A reason nobody wrote down is "not on record". Never invent one.
