# Waiting for the operator

What only you can do, where it is, and how to do it. This page is the one current list and stands alone. It replaces older lists in the reports under `docs/audits/`.

A Claude session cannot change a file under `.github/workflows/`: GitHub refuses that from its token. So a workflow change waits here as a patch file until you apply it.

## All open items

| # | What you get | Patch file | Changes | Depends on | Risk | Advice |
|---|---|---|---|---|---|---|
| 4 | [Reader key](#4-reader-key) | None, a setting of the routine | Nothing in the repository | Nothing | None. It costs money | When you want the last resort of the page reader back |
| 8 | [GitHub token](#8-github-token-for-the-advisory-list) (optional) | The diff in the section below | `cve-watch.yml` | Nothing | Low. It uses the token the run already has | Take it |

Item 8 is the only workflow change that waits. The other numbers are under [Closed](#closed) and are not used again.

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

- The name of your branch must not begin with `claude/`. The merge workflow takes such branches, and it cannot push a workflow change either.
- Commit with your own account. GitHub mails a failed scheduled run to the person who last changed its schedule.
- When `git apply --check` prints an error, stop. The workflow has changed since the patch was written. Ask a Claude session to write the patch again.

## 4. Reader key

The page reader has a last resort, a paid service (`jina`). Its keys have been out of credit since 2026-12-24. The fires work without it. A page that needs it is read another way or named as a gap.

1. Create a key at <https://jina.ai/api-dashboard/>.
2. Open the environment of the routine on claude.ai and put the key into the variable `JINA_API_KEYS`. Several keys are separated by commas. Never write a key into a file of this repository or into a chat.

**Check:** `python3 tools/fetch_source.py jina-usage` in a session with that environment prints the balance.

**Undo:** remove the variable.

Details: [operating.md](operating.md#4-set-up-the-routines), step 4.

## 8. GitHub token for the advisory list

**Optional. Nothing is broken without it.** The [CVE watch](operating.md#the-vulnerability-stream-and-the-computed-layer) reads GitHub's reviewed advisories. Without a token GitHub allows an address 60 calls an hour. A read needs one or two, but a runner shares its address with others, so a read can be refused with HTTP 403. The next one catches up. With a token the limit no longer depends on the address.

`tools/vuln_feeds.py` sends `GITHUB_TOKEN` when the environment has it, to `api.github.com` and to no other host. GitHub gives each run a token of its own, so you create no secret. The step that runs the watch only has to pass it on:

```diff
--- a/.github/workflows/cve-watch.yml
+++ b/.github/workflows/cve-watch.yml
@@ -49,4 +49,6 @@
       - name: Read the sources, commit and push what changed
         id: watch
+        env:
+          GITHUB_TOKEN: ${{ github.token }}
         run: |
           set -euo pipefail
```

**Steps:** bring the change to `main` through a pull request, as in [Before every patch](#before-every-patch).

**The cloud runs need no token.** Their network blocks this address by policy, with or without one. They say "not reachable from this place", and that is no fault.

**Check:** start **CVE watch** by hand under **Actions**. Its log names no error for GitHub.

**Undo:** remove the two lines.

## Closed

| Item | Why it is closed |
|---|---|
| 1. Publishing without false alarms | Applied on 2026-12-27. See [the workflows](architecture.md#workflows) |
| 2. Fire watch | Applied on 2026-12-27 as `fire-watch.yml`. How to set it: [operating.md](operating.md#fire-watch) |
| 3. CVE watch | Applied on 2026-12-27 as `cve-watch.yml`. How to stop it: [operating.md](operating.md#the-vulnerability-stream-and-the-computed-layer) |
| 5. Two old branches | Applied on 2026-12-27. The old branches are deleted |
| 6. Remove the weekly source check | Applied on 2026-12-27. Every intel fire does the check |
| 7. A rule against direct pushes to `main` | Answered with no on 2026-12-27. The `main-protect` ruleset stays as record [0059](adr/0059-the-ruleset-of-main-stops-deletion-and-force-pushes-the-rest.md) has it |
| `work/platform-review-2026-12-25/operator-claude-md.proposal.md`, the shorter `CLAUDE.md` | Overtaken. Its blocks stand in `CLAUDE.md`, some in a newer wording, and the lines its addendum corrects are gone. The compaction setting stands in `.claude/settings.json`. Do not apply it: it would bring back old text |

## For the session that adds or closes an item

Write a workflow change as a file `operator-<name>.patch.md` with one ` ```diff ` block. Test that it applies to the workflow files of `main`. Add a row to the table and a section with the same parts: what it does, why, steps, check, undo, when not. When the change is on `main`, move the row to "Closed" and correct what describes the old state: [operating.md](operating.md), [architecture.md](architecture.md#workflows), `site/README.md` and the notes in `.claude/memory/`.
