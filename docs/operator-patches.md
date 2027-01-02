# Waiting for the operator

What only you can do, where it is, and how to do it. This page is the one current list and stands alone. It replaces older lists in the reports under `docs/audits/`.

A Claude session does not change a file under `.github/workflows/`: a workflow runs with rights of its own, so a person applies the change. It waits here until you do. Whether GitHub would refuse a session that tried is [not verified](security.md#can-a-run-change-a-workflow).

## All open items

| # | What you get | Patch file | Changes | Depends on | Risk | Advice |
|---|---|---|---|---|---|---|
| 4 | [Reader key](#4-reader-key) | None, a setting of the routine | Nothing in the repository | Nothing | None. It costs money | When you want the last resort of the page reader back |
| 14 | [The profile check knows the instance file](#14-the-profile-check-knows-the-instance-file) | In the section | `compose-profile.yml`: 3 lines more | [Record 0092](adr/0092-an-instance-reads-upstream-and-builds-what-fits-nothing.md) on `main` | Low. The check only runs more often and stages one more composed file | With record 0092. It matters in an instance, and here it keeps the two the same |

Items 9 to 13 are on `main` and left this list. The steps on GitHub's settings that the security review proposes stand in [security.md](security.md#steps-for-the-operator). A number is not used again.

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

## 14. The profile check knows the instance file

**What it does:** the workflow **Compose org profile into prompts** also runs when `config/instance.yaml` or `prompts/quality-audit.md` changes, and on an operator branch it also stages `prompts/quality-audit.md`.

**Why:** one block of the audit prompt is composed from `upstream_url` in `config/instance.yaml` ([record 0092](adr/0092-an-instance-reads-upstream-and-builds-what-fits-nothing.md)). Without this a push that only sets or empties the address starts no check, and an operator branch gets the audit prompt composed but not committed. This repository has no `config/instance.yaml`, so nothing changes here. An instance applies the same three lines to its own workflow.

```diff
--- a/.github/workflows/compose-profile.yml
+++ b/.github/workflows/compose-profile.yml
@@ -34,10 +34,12 @@ on:
   push:
     paths:
       - "config/org-profile.yaml"
+      - "config/instance.yaml"
       - "config/harnesses.yaml"
       - "tools/compose_prompts.py"
       - "prompts/cti-run.md"
       - "prompts/verification.md"
+      - "prompts/quality-audit.md"
       - "agents/**"
       - "AGENTS.md"
       - "CLAUDE.md"
@@ -147,6 +149,7 @@ jobs:
           python3 tools/compose_prompts.py --write
           git add prompts/cti-run.md \
                   prompts/verification.md \
+                  prompts/quality-audit.md \
                   agents \
                   CLAUDE.md \
                   .claude/agents/cti-research.md \
```

**Steps:** save the block as `operator-instance.patch`, then `git apply operator-instance.patch` on a branch that is not `claude/*`, commit, push and merge by pull request. A session's token cannot push a workflow file.

**Check:** `git apply --check` accepts the block on `main`. After the merge, a push that changes `prompts/quality-audit.md` starts the workflow.

**Undo:** revert the pull request.

**When not:** never. The three lines only add paths.

## For the session that adds or closes an item

Write a workflow change as a file `operator-<name>.patch.md` with one ` ```diff ` block. Test that it applies to the workflow files of `main`. Add a row to the table and a section with the same parts: what it does, why, steps, check, undo, when not. When the change is on `main`, remove the row and the section and correct what describes the old state: [operating.md](operating.md), [architecture.md](architecture.md#workflows), `site/README.md` and the notes in `.claude/memory/`.
