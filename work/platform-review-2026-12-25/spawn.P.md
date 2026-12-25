# Task P: operator proposal for CLAUDE.md and settings

Read `work/platform-review-2026-12-25/common.md` first (rules and working style). Your output file is `work/platform-review-2026-12-25/operator-claude-md.proposal.md`. You edit no other file. `CLAUDE.md` and `.claude/settings.json` belong to the operator, so this is a proposal they apply by hand.

**Goal.** Turn lane L4's drafts into one file the operator can act on in five minutes.

**Sources.** `lanes/L4.md` finding 1 (the `CLAUDE.md` command table `:13-54` from 15,656 to 2,140 characters, the hard rules from 12,814 to 3,369) and finding 10 (`CLAUDE.md:123` says compaction near 400K, measured near 303K). The draft replacement text is in `scratch/L4/drafts.txt`, `drafts2.txt` and `claude-commands.txt`. `lanes/L1.md` finding 5 (compaction fails open on a new model id, a top-level compaction window fallback in `.claude/settings.json`) and finding 8.

**The file holds.** (1) Three lines on what changes and what it saves per fire and per audit, with L4's and L1's numbers. (2) The full replacement text for each `CLAUDE.md` section, ready to paste, each under a heading that names the lines it replaces. Check every draft against the current `CLAUDE.md`: no hard rule may lose its meaning, every command in the short table must exist (`python3 tools/<name>.py --help` exits 0), and each dropped command must be findable elsewhere (say where: `docs/operating.md` or the tool's `--help`). List anything a draft drops that you think must stay. (3) The one-line settings change from L1 finding 5, quoted from the L1 report, with its reason and its "untested in a routine" caveat. (4) No em dashes, no semicolons.

Return at most 10 lines: the file path, the character counts before and after per section, and anything you would not ship.
