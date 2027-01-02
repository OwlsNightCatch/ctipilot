# Waiting for the operator

What only you can do, where it is, and how to do it. This page is the one current list and stands alone. It replaces older lists in the reports under `docs/audits/`.

A Claude session does not change a file under `.github/workflows/`: a workflow runs with rights of its own, so a person applies the change. It waits here until you do. Whether GitHub would refuse a session that tried is [not verified](security.md#can-a-run-change-a-workflow).

## All open items

| # | What you get | Patch file | Changes | Depends on | Risk | Advice |
|---|---|---|---|---|---|---|
| 4 | [Reader key](#4-reader-key) | None, a setting of the routine | Nothing in the repository | Nothing | None. It costs money | When you want the last resort of the page reader back |
| 13 | [The profile check knows the files of both harnesses](#13-the-profile-check-knows-the-files-of-both-harnesses) | In the section | `compose-profile.yml`: 7 lines more | `config/harnesses.yaml` on `main` | Low. The check only runs more often and stages more generated files | After the harness-neutral change is on `main` |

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

**What it does:** the workflow **Compose org profile into prompts** also runs when `config/harnesses.yaml`, a definition under `agents/`, `AGENTS.md` or `CLAUDE.md` changes. On an operator branch it also stages the files that are generated since [record 0090](adr/0090-no-prompt-names-a-harness-agents-md-capability-words-and-one.md): the definitions under `agents/` (they hold the composed blocks now), `CLAUDE.md` and the OpenCode sheet.

**Why:** without it a push that changes only a harness text or a definition under `agents/` starts no check on GitHub, and an operator branch gets half a composition: the copies under `.claude/agents/` without their source. The gate of a fire and of a session still finds the drift.

```diff
--- a/.github/workflows/compose-profile.yml
+++ b/.github/workflows/compose-profile.yml
@@ -34,9 +34,13 @@
   push:
     paths:
       - "config/org-profile.yaml"
+      - "config/harnesses.yaml"
       - "tools/compose_prompts.py"
       - "prompts/cti-run.md"
       - "prompts/verification.md"
+      - "agents/**"
+      - "AGENTS.md"
+      - "CLAUDE.md"
       - ".claude/agents/cti-research.md"
       - ".claude/agents/cti-verification.md"
       - "tools/harness_files.py"
@@ -143,9 +147,12 @@
           python3 tools/compose_prompts.py --write
           git add prompts/cti-run.md \
                   prompts/verification.md \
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

## For the session that adds or closes an item

Write a workflow change as a file `operator-<name>.patch.md` with one ` ```diff ` block. Test that it applies to the workflow files of `main`. Add a row to the table and a section with the same parts: what it does, why, steps, check, undo, when not. When the change is on `main`, remove the row and the section and correct what describes the old state: [operating.md](operating.md), [architecture.md](architecture.md#workflows), `site/README.md` and the notes in `.claude/memory/`.
