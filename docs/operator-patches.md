# Waiting for the operator

What only you can do, where it is, and how to do it. This page is the one current list and stands alone. It replaces older lists in the reports under `docs/audits/`.

A Claude session cannot change a file under `.github/workflows/`: GitHub refuses that from its token. So a workflow change waits here as a patch file until you apply it.

## All open items

The patch files lie in [`work/platform-review-2026-12-25/`](../work/platform-review-2026-12-25/).

| # | What you get | Patch file | Changes | Depends on | Risk | Advice |
|---|---|---|---|---|---|---|
| 1 | [Publishing without false alarms](#1-publishing-without-false-alarms) | `operator-workflow.patch.md` | `auto-merge-claude.yml`, `deploy-site.yml` | Nothing | Medium. Both workflows carry every publication. A mistake would hold runs back until you undo it | Apply |
| 2 | [Fire watch](#2-fire-watch-an-alarm-when-no-run-lands), a mail when no run lands | `operator-fire-watch.patch.md` | Adds `fire-watch.yml` | Nothing | Low. It only reads. At worst it sends a mail too many | Apply |
| 3 | [CVE watch](#3-cve-watch-reading-between-two-fires), new CVE leads between two fires | `operator-cve-watch.patch.md` | Adds `cve-watch.yml` | `python3 tools/vuln.py watch` on `main` (v4.161) | Low. It commits up to two state files to `main` and starts a site build, three times a day. Never run on GitHub so far | Optional. Useful with one or two fires a day |
| 4 | [Reader key](#4-reader-key) | None, a setting of the routine | Nothing in the repository | Nothing | None. It costs money | When you want the last resort of the page reader back |
| 5 | [Two old branches](#5-two-old-branches) | None, two commands | Deletes two branches on GitHub | Nothing | Low. Git cannot bring back what is only on them | Tidy up when you like |

The patches touch different files. Apply them in any order, one at a time. One at a time shows you which one is at fault when something breaks.

## Before every patch

**You need** a clone on your own computer and a GitHub account with write access. Not a Claude session. You go through a pull request, because the `main-protect` ruleset refuses a direct push to `main`.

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

## 1. Publishing without false alarms

**What it does**

- A merge run whose branch is already merged and gone ends green instead of red.
- A branch is deleted only while it still points at the merged commit. A push that lands in between is kept.
- A site build is no longer skipped because another run was skipped at the same moment.
- A direct push to `main` that changes only `config/`, `attack/`, `tools/` or `threat-model/` also builds the site.

**Why.** Red runs that mean nothing hide the ones that do. A push between merge and deletion is lost today. A change of your profile or threat model that goes straight to `main` stays off the site until the next run.

**Steps**

1. Make a branch and apply the patch:

   ```bash
   git fetch origin
   git switch -c operator/workflow origin/main
   awk '/^```diff$/{f=1;next} /^```$/{f=0} f' work/platform-review-2026-12-25/operator-workflow.patch.md > /tmp/patch.diff
   git apply --check /tmp/patch.diff && git apply /tmp/patch.diff
   ```

2. Read the change. Two files are modified:

   ```bash
   git status --short .github/
   git diff
   ```

3. Commit and push:

   ```bash
   git add .github/workflows/
   git commit -m "Apply the workflow patch"
   git push -u origin operator/workflow
   ```

4. Open the link that GitHub prints, create the pull request, merge it, delete the branch.

**Check**

1. Under **Actions** a run of **Deploy GitHub Pages site** starts after the merge. It must end green.
2. This prints one line:

   ```bash
   git fetch origin && git grep -n '"config/\*\*"' origin/main -- .github/workflows/deploy-site.yml
   ```

3. After the next fire: its run of **Auto-merge claude/\* branches to main** is green, its branch is gone, and the fire stands on <https://ctipilot.ch/ops/>.

**Undo.** Open the merged pull request on GitHub, press **Revert**, merge the new pull request. When a fire did not reach `main` in the meantime, start **Auto-merge claude/\* branches to main** by hand under **Actions** with the name of its branch.

**When not.** Shortly before a fire starts: you want to see the next one publish.

## 2. Fire watch: an alarm when no run lands

**What it does.** Every six hours it reads the name of the newest intel run record on `main`. When that fire started more than 36 hours ago, the run turns red and GitHub mails you. It only reads and needs no secret.

**Why.** Nothing notices today when the routine stops. No fire ran on 2026-12-08 and 2026-12-09, and no message told anyone.

**Steps**

1. Make a branch and apply the patch:

   ```bash
   git fetch origin
   git switch -c operator/fire-watch origin/main
   awk '/^```diff$/{f=1;next} /^```$/{f=0} f' work/platform-review-2026-12-25/operator-fire-watch.patch.md > /tmp/patch.diff
   git apply --check /tmp/patch.diff && git apply /tmp/patch.diff
   ```

2. Read the new file:

   ```bash
   cat .github/workflows/fire-watch.yml
   ```

3. Commit and push:

   ```bash
   git add .github/workflows/
   git commit -m "Add the fire watch"
   git push -u origin operator/fire-watch
   ```

4. Open the link that GitHub prints, create the pull request, merge it, delete the branch.
5. **Only if you do not run once a day**, set the threshold: **Settings**, **Secrets and variables**, **Actions**, **Variables**, new variable `FIRE_MAX_AGE_HOURS`. Take one and a half to two times the time between two fires, for example 12 for four fires a day. Without the variable it is 36.

**Check**

1. **Actions**, **Fire watch**, **Run workflow**, `max_age_hours` 1. It must turn red, unless a fire started within the last hour, and you must get a mail. No mail: turn on Actions mails in your GitHub notification settings.
2. Run it again with the field empty. It must be green, and the log names the newest fire.

**Undo.** At once: **Actions**, **Fire watch**, the menu with three dots, **Disable workflow**. For good: **Revert** on the merged pull request.

**When not.** Before a planned pause raise the variable or disable the workflow. Otherwise you get up to four mails a day.

## 3. CVE watch: reading between two fires

**What it does.** At 10:17, 16:17 and 22:17 UTC it runs `python3 tools/vuln.py watch`: it reads the public CVE list, the KEV catalogue of CISA and EPSS, and commits what it read to `main`. New leads wait there for the next fire, which researches them. It also notices when a CVE that a fire dropped is exploited now. Then it starts the site build. Every run that could read does this, also when it found no lead, so expect three small commits and three site builds a day.

No agent, no model and no secret is involved. It judges nothing, publishes no finding and sends no message. It commits only the files that the tool names, mainly `state/cve_stream.json` and `state/cve_history.jsonl`. When a fire was faster, it reads again and overwrites nothing.

**Why.** With one fire a day a lead stands on the site up to 18 hours earlier. With four or more fires a day you do not need it. No fire depends on it.

**Steps**

1. Check that the release with the command is on `main`. This must print `ready`:

   ```bash
   git fetch origin && git cat-file -e origin/main:state/cve_history.jsonl && echo ready
   ```

2. Make a branch and apply the patch:

   ```bash
   git switch -c operator/cve-watch origin/main
   awk '/^```diff$/{f=1;next} /^```$/{f=0} f' work/platform-review-2026-12-25/operator-cve-watch.patch.md > /tmp/patch.diff
   git apply --check /tmp/patch.diff && git apply /tmp/patch.diff
   ```

3. Read the new file. **If your fire does not start at 03:55 UTC**, change the hours in the `cron` line, so that no run starts within two hours before a fire:

   ```bash
   cat .github/workflows/cve-watch.yml
   ```

4. Commit and push:

   ```bash
   git add .github/workflows/
   git commit -m "Add the CVE watch"
   git push -u origin operator/cve-watch
   ```

5. Open the link that GitHub prints, create the pull request, merge it, delete the branch.

**Check**

1. **Actions**, **CVE watch**, **Run workflow**. It must end green. The log says how many records it read and how many leads wait. "Nothing new, nothing to commit." means that a source could not be read, and the line above names it. The next run starts at the same place, so only act when it stays that way for a day.
2. This names its commit, and a run of **Deploy GitHub Pages site** starts right after it:

   ```bash
   git fetch origin && git log origin/main -3 --oneline --grep '^cve-watch'
   ```

3. After the next fire: <https://ctipilot.ch/stream/> shows each of these leads once, with what became of it.

**What nobody could test before you.** The workflow has never run on GitHub. Three things show only there: the run itself, whether the `main-protect` ruleset accepts its push, and whether its call starts the site build. Check 1 shows the first two, check 2 the third. When the push is refused, nothing has changed. When only the site build does not start, the commit is on `main` and the next fire builds the site.

**If it ends red with "push failed after 3 attempts",** the ruleset refuses the push of the workflow. Nothing was changed. `source-health.yml` pushes in the same way, so compare the two in **Settings**, **Rules**.

**Undo.** At once: **Actions**, **CVE watch**, the menu with three dots, **Disable workflow**. For good: **Revert** on the merged pull request. The leads it found may stay.

**When not.** Before the release is on `main` (step 1), and with four or more fires a day. In a private repository each run and its site build count against your Actions minutes.

## 4. Reader key

The page reader has a last resort, a paid service (`jina`). Its keys have been out of credit since 2026-12-24. The fires work without it. A page that needs it is read another way or named as a gap.

1. Create a key at <https://jina.ai/api-dashboard/>.
2. Open the environment of the routine on claude.ai and put the key into the variable `JINA_API_KEYS`. Several keys are separated by commas. Never write a key into a file of this repository or into a chat.

**Check:** `python3 tools/fetch_source.py jina-usage` in a session with that environment prints the balance.

**Undo:** remove the variable.

Details: [operating.md](operating.md#4-set-up-the-routines), step 4.

## 5. Two old branches

`cleanup/2026-10-18-carry-forward` and `cleanup/2026-10-21-wave-04-wip` belong to the store cleanup program, which is retired. Nothing uses them.

1. If you want to be sure, look at what only they hold:

   ```bash
   git fetch origin
   git log --oneline origin/main..origin/cleanup/2026-10-18-carry-forward
   git log --oneline origin/main..origin/cleanup/2026-10-21-wave-04-wip
   ```

2. Delete them. This cannot be undone once GitHub has removed the commits:

   ```bash
   git push origin --delete cleanup/2026-10-18-carry-forward cleanup/2026-10-21-wave-04-wip
   ```

**Check:** `git ls-remote --heads origin 'cleanup/*'` prints nothing.

## What was tested

On 2026-12-26 each of the three patches was applied with exactly the commands above to the workflow files of `main`: alone, and all three one after the other in both orders. All workflow files are valid YAML afterwards.

The step of patch 3 that reads, commits and pushes also ran as written against a local copy of the repository with the live public sources. Its first push was refused because another commit was faster. The second read started again on the new state and went through.

Not tested for any patch: the pull request and a run on GitHub. For patch 3 that includes its push through the ruleset and the call that starts the site build.

## Closed

| Item | Why it is closed |
|---|---|
| `work/platform-review-2026-12-25/operator-claude-md.proposal.md`, the shorter `CLAUDE.md` | Overtaken. Its blocks stand in `CLAUDE.md`, some in a newer wording, and the lines its addendum corrects are gone. The compaction setting stands in `.claude/settings.json`. Do not apply it: it would bring back old text |

## For the session that adds or closes an item

Write a workflow change as a file `operator-<name>.patch.md` with one ` ```diff ` block. Test it with the commands above. Add a row to the table and a section with the same parts: what it does, why, steps, check, undo, when not. When the change is on `main`, move the row to "Closed" and correct what describes the old state: [operating.md](operating.md), [architecture.md](architecture.md#workflows), `site/README.md` and the notes in `.claude/memory/`.
