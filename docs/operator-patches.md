# Waiting for the operator

What only you can do, where it is, and how to do it. This page is the one current list and stands alone. It replaces older lists in the reports under `docs/audits/`.

A Claude session does not change a file under `.github/workflows/`: a workflow runs with rights of its own, so a person applies the change. It waits here until you do. Whether GitHub would refuse a session that tried is [not verified](security.md#can-a-run-change-a-workflow).

## All open items

| # | What you get | Patch file | Changes | Depends on | Risk | Advice |
|---|---|---|---|---|---|---|
| 4 | [Reader key](#4-reader-key) | None, a setting of the routine | Nothing in the repository | Nothing | None. It costs money | When you want the last resort of the page reader back |
| 9 | [Time limits, and no token beside the site build](#9-time-limits-and-no-token-beside-the-site-build) | The diff in the section below | `auto-merge-claude.yml`, `compose-profile.yml`, `deploy-site.yml` | Nothing | Low. A job that runs longer than its limit is stopped | Take it |
| 10 | [No merge that drops one side](#10-no-merge-that-drops-one-side) | The diff in the section below | `auto-merge-claude.yml` | Nothing. It applies before or after item 9 | None known. The removed lines cannot run while `tools/merge_state.py` exists | Take it with item 9 |

Items 9 and 10 are the workflow changes that wait. The steps on GitHub's settings that the security review proposes stand in [security.md](security.md#steps-for-the-operator). A number is not used again.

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

## 9. Time limits, and no token beside the site build

**What it does.** The merge gets a limit of 20 minutes, the deploy 30 and the profile check 15. Without one a job that hangs runs for six hours, and the merge workflow holds up every later branch meanwhile. The deploy also takes its token off the disk before it builds the site. The step that publishes has its own.

**Why.** The build runs code that runs may change. It needs no token, so it should find none.

```diff
diff --git a/.github/workflows/auto-merge-claude.yml b/.github/workflows/auto-merge-claude.yml
index 346f9b9a8..4b5d63a6d 100644
--- a/.github/workflows/auto-merge-claude.yml
+++ b/.github/workflows/auto-merge-claude.yml
@@ -77,6 +77,7 @@ concurrency:
 jobs:
   merge:
     runs-on: ubuntu-latest
+    timeout-minutes: 20
     steps:
       - name: Clone repo (shell-only, no Actions)
         env:
diff --git a/.github/workflows/compose-profile.yml b/.github/workflows/compose-profile.yml
index 8b5a007d5..193717e3c 100644
--- a/.github/workflows/compose-profile.yml
+++ b/.github/workflows/compose-profile.yml
@@ -51,6 +51,7 @@ concurrency:
 jobs:
   compose:
     runs-on: ubuntu-latest
+    timeout-minutes: 15
     steps:
       - name: Clone repo (shell-only, no Actions)
         env:
diff --git a/.github/workflows/deploy-site.yml b/.github/workflows/deploy-site.yml
index 8e8ee1e7f..e3abfbeb6 100644
--- a/.github/workflows/deploy-site.yml
+++ b/.github/workflows/deploy-site.yml
@@ -51,6 +51,7 @@ permissions:
 jobs:
   build-and-deploy:
     runs-on: ubuntu-latest
+    timeout-minutes: 30
     # No `if:` on the auto-merge conclusion: the job always builds the current
     # `main`, so deploying after a failed merge is harmless. A skipped run
     # used to cancel the in-flight deploy and leave the site stale.
@@ -74,6 +75,10 @@ jobs:
           # so the build no longer depends on adding-commit dates.
           git fetch --no-tags origin main
           git checkout -B main origin/main
+          # The build needs no token, so none stays on disk while it runs. The
+          # publish step below brings its own.
+          git remote remove origin
+          rm -f .git/FETCH_HEAD
 
       - name: Build site bundle
         run: python3 site/build.py
```

**Steps:** copy the diff into a file outside the repository, run `git apply --check <file>` and `git apply <file>`, and bring the change to `main` through a pull request, as in [Before every patch](#before-every-patch).

**Check:** start **Deploy GitHub Pages site** by hand under **Actions**. It ends green and the site shows the newest run.

**Undo:** revert the pull request.

**When not:** when a deploy or a merge has taken longer than half of its limit. The durations stand under **Actions**. They were not available when the limits were chosen.

## 10. No merge that drops one side

**What it does.** When a branch and `main` changed the same state file, the merge workflow calls `tools/merge_state.py`, which keeps the work of both sides. The workflow still holds an older way for the case that this tool is missing: it takes the whole file of one side. The patch removes it. Should the tool ever be missing, the merge stops with an error.

**Why.** The older way throws away what the other side recorded, such as the CVE records of a run. The tool is on `main`, so these lines have no use.

```diff
diff --git a/.github/workflows/auto-merge-claude.yml b/.github/workflows/auto-merge-claude.yml
index 346f9b9a8..0fdf83c44 100644
--- a/.github/workflows/auto-merge-claude.yml
+++ b/.github/workflows/auto-merge-claude.yml
@@ -38,12 +38,9 @@ name: Auto-merge claude/* branches to main
 #         - entities/registry.yaml    block merge by entity key (both
 #                                     sides' new entities survive)
 #         - state/coverage_backlog.md row merge (struck on either side wins)
-#      The former whole-file `--ours` / `--theirs` fallback discarded the
-#      other side's work: a concurrent fire's CVE records, its registered
-#      entities (leaving its entries pointing at keys that no longer
-#      existed) and its source-recipe fixes. If merge_state.py is absent
-#      (a branch cut before it existed AND main without it) the legacy
-#      rules still apply. After resolution, complete the merge, push main,
+#      A whole side is never taken: that would discard a concurrent fire's
+#      CVE records, entities and source-recipe fixes. After resolution,
+#      complete the merge, push main,
 #      delete the branch. Any path merge_state.py cannot prove sound, and
 #      any conflict outside these paths, fails loud with an `::error::`
 #      annotation so the operator notices and resolves.
@@ -204,51 +201,14 @@ jobs:
           # Conflict — resolve the shared state files structurally (see the
           # header). merge_state.py exits 0 when every conflicted path is
           # resolved; otherwise it leaves the rest in the index and lists them.
-          if [ -f tools/merge_state.py ]; then
-            if python3 tools/merge_state.py resolve; then
-              git commit -m "Auto-merge $BRANCH into main (state files merged structurally by tools/merge_state.py)"
-              git push origin main
-              delete_branch
-              echo "Merged $BRANCH into main (merge commit + structural state merge); deleted feature branch."
-              exit 0
-            fi
-            echo "::error::Merge conflict that tools/merge_state.py could not resolve; resolve manually."
-            git diff --name-only --diff-filter=U
-            git merge --abort || true
-            exit 1
-          fi
-
-          # Legacy fallback (merge_state.py not present on either side).
-          UNRESOLVED=""
-          while IFS= read -r conflict_path; do
-            [ -z "$conflict_path" ] && continue
-            case "$conflict_path" in
-              state/cves_seen.json|state/source_health.json|entities/registry.yaml)
-                echo "::notice::auto-resolving $conflict_path with --ours (routine's fresh state)"
-                git checkout --ours -- "$conflict_path"
-                git add -- "$conflict_path"
-                ;;
-              sources/sources.json)
-                echo "::notice::auto-resolving $conflict_path with --theirs (main's curated sources)"
-                git checkout --theirs -- "$conflict_path"
-                git add -- "$conflict_path"
-                ;;
-              *)
-                UNRESOLVED="${UNRESOLVED}${conflict_path}"$'\n'
-                ;;
-            esac
-          done < <(git diff --name-only --diff-filter=U)
-
-          if [ -n "$UNRESOLVED" ]; then
-            echo "::error::Merge conflict in paths outside the auto-resolution rules; resolve manually."
-            printf '%s' "$UNRESOLVED"
-            git merge --abort || true
-            exit 1
+          if python3 tools/merge_state.py resolve; then
+            git commit -m "Auto-merge $BRANCH into main (state files merged structurally by tools/merge_state.py)"
+            git push origin main
+            delete_branch
+            echo "Merged $BRANCH into main (merge commit + structural state merge); deleted feature branch."
+            exit 0
           fi
-
-          # All conflicts auto-resolved — complete the merge.
-          git commit -m "Auto-merge $BRANCH into main (auto-resolved: state/* → ours, sources/sources.json → theirs)"
-          git push origin main
-          delete_branch
-          echo "Merged $BRANCH into main (merge commit + auto-resolution); deleted feature branch."
-          exit 0
+          echo "::error::Merge conflict that tools/merge_state.py could not resolve; resolve manually."
+          git diff --name-only --diff-filter=U
+          git merge --abort || true
+          exit 1
```

**Steps:** copy the diff into a file outside the repository, run `git apply --check <file>` and `git apply <file>`, and bring the change to `main` through a pull request, as in [Before every patch](#before-every-patch).

**Check:** the next run's branch merges, and **Actions** shows a green **Auto-merge**.

**Undo:** revert the pull request.

**When not:** when `tools/merge_state.py` is not on your `main`.

## For the session that adds or closes an item

Write a workflow change as a file `operator-<name>.patch.md` with one ` ```diff ` block. Test that it applies to the workflow files of `main`. Add a row to the table and a section with the same parts: what it does, why, steps, check, undo, when not. When the change is on `main`, remove the row and the section and correct what describes the old state: [operating.md](operating.md), [architecture.md](architecture.md#workflows), `site/README.md` and the notes in `.claude/memory/`.
