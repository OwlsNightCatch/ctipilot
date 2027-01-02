---
name: permission-rules-edit-covers-write
description: Open before adding or changing a file permission rule in the Claude Code settings
type: reference
area: operations
---

# Permission rules for files (Claude Code)

## Rules

- **Write a file permission rule as `Edit(path)`, never add a `Write(path)` rule.** Why: in Claude Code the file permission checks match only `Edit(path)`. A `Write(path)` allow rule is never consulted and causes a warning at start. `Edit(path)` covers all tools that change files: the edit tool, the write tool and the notebook edit tool.
