# Prompts and docs of release v4.163: common part

You work in `/home/user/ctipilot` on branch `claude/loving-gauss-q4tig1`. Do not commit, push, or switch branches. The commander does that.

**What happened.** The architecture challenge of 2026-12-26 (`docs/audits/2026-12-26-architecture-challenge.md`) found defects. The operator ordered them built. Seven implementers changed tools and the site and wrote reports under `work/platform-review-2026-12-26/impl/` (`S1.md`, `S2.md`, `T1.md` to `T5.md`). Each report ends with "Needed elsewhere": the wording that prompts and docs need. The operator then answered four questions. The answers and their binding shapes are in `work/platform-review-2026-12-26/contracts.md`. Two more implementers (`impl/T4b.md`, `impl/S1b.md`) are building those contracts in the tools and the site while you work, so write C1 to C4 from the contracts file.

**Read first:** `CLAUDE.md`, `.claude/rules/prompt-editing.md`, `contracts.md`, then the "Needed elsewhere" part of every `impl/*.md` (read the rest of a report when you need to know what a tool now does). Before you change what a decision record covers, read the record.

**Rules.**
1. Edit only the files your brief names as yours. Something needed in another file goes under "Needed elsewhere" in your report.
2. Check every command you quote against the tool as it stands now (`--help`, or run it on a fixture). A prompt that names an option that does not exist breaks a fire. `python3 tools/test_prompt_commands.py` must pass.
3. Check every claim you write against the code or the implementer's report. Do not copy a number you did not find there.
4. Write the way the files are written: plain sentences, the present tense, one idea each, no em dashes, no semicolons, no filler. A prompt line tells an agent what to do and why in as few words as it takes. Do not add emphasis words or capitals for stress. Do not lengthen a prompt beyond what the change needs: each line of `prompts/cti-run.md` is paid for in every fire.
5. A hard invariant of `CLAUDE.md` is never weakened. The four operator answers are the only changes to operator decisions, and each is written as narrowly as the contract states it.
6. Never hand-edit an `ORG-PROFILE` managed block. `python3 tools/compose_prompts.py --check` must pass at the end.
7. Blank the reader keys for anything you run: `JINA_API_KEYS= JINA_API_KEY= <command>`. No network call that carries an organization value.
8. Scratch files go under `/tmp/pr-<your-set>/`, never into the tree.

**Output.** A report file (named in your brief) of at most 120 lines: each file changed and what changed in it, each "Needed elsewhere" request and whether you took it, changed it (why) or left it (why), the checks you ran with their result lines, and your own "Needed elsewhere". Then return at most 25 lines to the commander: what is done, what is not, what the commander must decide.
