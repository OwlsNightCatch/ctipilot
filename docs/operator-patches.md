# Waiting for the operator

What only you can do, where it is, and how to do it. This page is the one current list and stands alone. It replaces older lists in the reports under `docs/audits/`.

A Claude session does not change a file under `.github/workflows/`: a workflow runs with rights of its own, so a person applies the change. It waits here until you do. Whether GitHub would refuse a session that tried is [not verified](security.md#can-a-run-change-a-workflow).

## All open items

| # | What you get | Patch file | Changes | Depends on | Risk | Advice |
|---|---|---|---|---|---|---|
| 4 | [Reader key](#4-reader-key) | None, a setting of the routine | Nothing in the repository | Nothing | None. It costs money | When you want the last resort of the page reader back |
| 13 | [The profile check knows the files of both harnesses](#13-the-profile-check-knows-the-files-of-both-harnesses) | In the section | `compose-profile.yml`: 10 lines more | `config/harnesses.yaml` on `main` | Low. The check only runs more often and stages more generated files | After the harness-neutral change is on `main` |
| 14 | [Two session rules say how an instance keeps up](#14-two-session-rules-say-how-an-instance-keeps-up) | None, two paragraphs in the section | `.claude/rules/prompt-editing.md` and `.claude/rules/decision-records.md`: one paragraph each | [Record 0091](adr/0091-an-instance-reads-upstream-and-builds-what-fits-nothing.md) on `main` | None here: both paragraphs speak to an instance only | With record 0091 |
| 15 | [Three memory notes still describe the pull](#15-three-memory-notes-still-describe-the-pull) | None, the text in the section | `.claude/memory/`: three notes changed, one new, one index line | [Record 0091](adr/0091-an-instance-reads-upstream-and-builds-what-fits-nothing.md) on `main` | None. Notes for sessions, no fire reads them as a rule | With record 0091 |

Items 9 to 12 are on `main` and left this list. The steps on GitHub's settings that the security review proposes stand in [security.md](security.md#steps-for-the-operator). A number is not used again.

## Before every patch

**You need** a clone on your own computer and a GitHub account with write access. Not a Claude session. You go through a pull request. GitHub would let you push to `main` directly, but this repository does not do that, and the pull request gives you one place to read the change and to undo it.

**Do not apply a patch while an intel run or an audit is working.** You are clear when both hold:

1. <https://claude.ai/code/routines> shows no running session for this repository.
2. This prints nothing:

   ```bash
   git ls-remote --heads origin 'claude/*'
   ```

An intel run takes two hours as a rule and took five at most since November. An audit takes three to five.

**Three rules**

- The name of your branch must not begin with `claude/`. The merge workflow takes such branches and would merge yours before anybody read it.
- Commit with your own account. GitHub mails a failed scheduled run to the person who last changed its schedule.
- When `git apply --check` prints an error, stop. The workflow has changed since the patch was written. Ask a Claude session to write the patch again.

## 4. Reader key

The page reader has a last resort, a paid service (`jina`). Its keys have been out of credit since 2026-12-24. The fires work without it. A page that needs it is read another way or named as a gap.

1. Create a key at <https://jina.ai/api-dashboard/>.
2. Open the environment of the routine on claude.ai and put the key into the variable `JINA_API_KEYS`. Several keys are separated by commas. Never write a key into a file of this repository or into a chat.

**Check:** `python3 tools/fetch_source.py jina-usage` in a session with that environment prints the balance.

**Undo:** remove the variable.

Details: [operating.md](operating.md#4-set-up-the-routines), step 4.

## 13. The profile check knows the files of both harnesses

**What it does:** the workflow **Compose org profile into prompts** also runs when `config/harnesses.yaml`, a definition under `agents/`, `AGENTS.md` or `CLAUDE.md` changes. On an operator branch it also stages the files that are generated since [record 0090](adr/0090-no-prompt-names-a-harness-agents-md-capability-words-and-one.md): the definitions under `agents/` (they hold the composed blocks now), `CLAUDE.md` and the OpenCode sheet. It also knows the audit prompt, whose one block the composer renders from `config/instance.yaml` since [record 0091](adr/0091-an-instance-reads-upstream-and-builds-what-fits-nothing.md). That file exists only in an organization's own copy, so here the two lines change nothing.

**Why:** without it a push that changes only a harness text or a definition under `agents/` starts no check on GitHub, and an operator branch gets half a composition: the copies under `.claude/agents/` without their source. The gate of a fire and of a session still finds the drift.

```diff
--- a/.github/workflows/compose-profile.yml
+++ b/.github/workflows/compose-profile.yml
@@ -34,9 +34,15 @@
   push:
     paths:
       - "config/org-profile.yaml"
+      - "config/harnesses.yaml"
+      - "config/instance.yaml"
       - "tools/compose_prompts.py"
       - "prompts/cti-run.md"
       - "prompts/verification.md"
+      - "prompts/quality-audit.md"
+      - "agents/**"
+      - "AGENTS.md"
+      - "CLAUDE.md"
       - ".claude/agents/cti-research.md"
       - ".claude/agents/cti-verification.md"
       - "tools/harness_files.py"
@@ -143,9 +149,13 @@
           python3 tools/compose_prompts.py --write
           git add prompts/cti-run.md \
                   prompts/verification.md \
+                  prompts/quality-audit.md \
+                  agents \
+                  CLAUDE.md \
                   .claude/agents/cti-research.md \
                   .claude/agents/cti-verification.md \
                   .opencode/agents \
+                  .opencode/instructions/harness.md \
                   .opencode/plugins/ctipilot.ts \
                   opencode.jsonc
           if git diff --cached --quiet; then
```

**Steps:** copy the diff into a file outside the repository, run `git apply --check <file>` and `git apply <file>`, and bring the change to `main` through a pull request, as in [Before every patch](#before-every-patch).

**Check:** change a text of `config/harnesses.yaml` on a branch that does not start with `claude/` and push it. The run commits `CLAUDE.md` and the generated files, and `python3 tools/compose_prompts.py --check` exits 0 on the branch afterwards.

**Undo:** revert the pull request.

**When not:** when `config/harnesses.yaml` is not on your `main`.

## 14. Two session rules say how an instance keeps up

**What it does:** two rule files under `.claude/rules/` still tell an instance that the prompt banner, `prompts/CHANGELOG.md` and `docs/adr/` "arrive with `fork_sync.py pull`". That command is gone ([record 0091](adr/0091-an-instance-reads-upstream-and-builds-what-fits-nothing.md)). The session that removed it could not write these two files: the check of its permission mode refused both edits.

**Why:** a session in an instance that edits a prompt loads `prompt-editing.md` and reads a rule that no longer holds. `AGENTS.md`, the audit prompt and the guide already say the new rule, so nothing breaks until you do this, but the two files contradict them.

**Steps:** replace one paragraph in each file, in your own editor, and bring both to `main` through a pull request.

In `.claude/rules/prompt-editing.md`, the paragraph that starts with `**In an instance**` becomes:

```text
**In an instance** (`config/instance.yaml` exists) the rule applies as it stands, with the instance's own numbers: nothing is merged with upstream ([0091](../../docs/adr/0091-an-instance-reads-upstream-and-builds-what-fits-nothing.md)), so the banner and `prompts/CHANGELOG.md` of the copy are its own, and an edit built for an upstream change names the upstream commit in its entry. Upstream's banner and changelog are never copied. A decision of the instance goes to `docs/decisions/`, never to `docs/adr/`.
```

In `.claude/rules/decision-records.md`, the bullet that starts with `**In an instance**` becomes:

```text
- **In an instance** (`config/instance.yaml` exists), `docs/adr/` holds upstream's records, taken as they are when the audit reviews upstream (`python3 tools/upstream_review.py take <path>`). Write the instance's own decisions with `--dir docs/decisions` on all three commands, and never a file under `docs/adr/`.
```

**Check:** `grep -rn "fork_sync.py pull" .claude/rules` prints nothing.

**Undo:** revert the pull request.

**When not:** never. Both paragraphs are read in an instance only.

## 15. Three memory notes still describe the pull

**What it does:** three notes under `.claude/memory/` still say that an instance takes the platform with `fork_sync.py pull`, and no note holds the order of 2027-01-02. The session that removed the command could not write under `.claude/memory/`: the check of its permission mode refused the edits.

**Why:** a later session reads these notes as what is true. `AGENTS.md`, the guide and [record 0091](adr/0091-an-instance-reads-upstream-and-builds-what-fits-nothing.md) say the new rule, so the notes contradict them until this is done.

**Steps:** in an interactive session, or in your own editor:

1. `customization-framework.md`: the bullet that starts with `**A fork pulls the platform with` becomes

   ```text
   - **An instance never merges with upstream** (2027-01-02, record 0091): not with `git merge upstream/main`, which brings this repository's entries and history, and not with a tool. Its audit reads upstream with `python3 tools/upstream_review.py` and builds what fits. `config/fork-manifest.yaml` classifies every path (platform, instance, shared), the instance's own state is `config/instance.yaml`. Guides: `docs/private-deployment.md`, `docs/customization.md`.
   ```

   and the bullet after it becomes

   ```text
   - A new config key ships empty, and empty means the default: an instance's audit adds each new key by hand and empty, so a feature is off there until somebody sets it.
   ```

2. `intel-providers-composed-lines.md`: the bullet that starts with ``**`tools/fork_sync.py` `merge_one` `` becomes

   ```text
   - **Keep the `tools:` line plain: names and commas.** The composer refuses to join a grant to a line in another form (a block list, quotes, a comment). An instance with a provider builds upstream's change of that line by hand, since nothing merges any more (record 0091).
   ```

3. `operator-directive-2026-12-25-threat-model.md`: "because every other memory file flows to forks (0036)" becomes "because an instance's review of upstream shows every other memory file (0036, now 0091)".

4. A new note `operator-directive-2027-01-02-upstream-review.md` with the order in the operator's own words and these rules for a session: never bring back a merge or a `pull`. Never write a text, a tool or a report line that proposes sending something upstream. Every git call on upstream goes through `Upstream.git` of `tools/upstream_review.py` and its allowlists. The audit's duty is composed from `upstream_url` of `config/instance.yaml`, never static prompt text. What the review leaves out comes from `config/fork-manifest.yaml` only. An instance counts its own prompt versions and writes no record under `docs/adr/`. Then one line for it in `MEMORY.md` under "Operator directives and decisions".

**Check:** `grep -rn "fork_sync.py pull\|merge_one" .claude/memory` prints nothing.

**Undo:** revert the commit.

**When not:** never.

## For the session that adds or closes an item

Write a workflow change as a file `operator-<name>.patch.md` with one ` ```diff ` block. Test that it applies to the workflow files of `main`. Add a row to the table and a section with the same parts: what it does, why, steps, check, undo, when not. When the change is on `main`, remove the row and the section and correct what describes the old state: [operating.md](operating.md), [architecture.md](architecture.md#workflows), `site/README.md` and the notes in `.claude/memory/`.
