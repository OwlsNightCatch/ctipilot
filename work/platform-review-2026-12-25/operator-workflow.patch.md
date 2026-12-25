# Operator patch: publish workflows

The routine token cannot push workflow files. Apply from the repo root on a fresh `main`:

```bash
awk '/^```diff$/{f=1;next} /^```$/{f=0} f' work/platform-review-2026-12-25/operator-workflow.patch.md | git apply
```

What it does:

- `auto-merge-claude.yml`: a push run whose branch is gone exits 0 when its commit is already in `main`. Otherwise it still fails.
- `auto-merge-claude.yml`: the branch is deleted only while it still points at the merged commit (lease). A push that lands in between is no longer dropped.
- `deploy-site.yml`: `concurrency` moves to the job, and the job no longer skips after a failed merge.
- `deploy-site.yml`: direct pushes to `config/**`, `attack/**`, `tools/**` and `threat-model/**` also deploy.

Tested: `git apply --check`, YAML parse, `bash -n`, and the merge step against a local bare repo (fast-forward, rerun with branch gone, gone with unmerged commit, push between merge and delete).

```diff
--- a/.github/workflows/auto-merge-claude.yml
+++ b/.github/workflows/auto-merge-claude.yml
@@ -131,12 +131,38 @@
       - name: Merge feature branch into main
         env:
           BRANCH: ${{ steps.branch.outputs.name }}
+          EVENT: ${{ github.event_name }}
+          PUSHED_SHA: ${{ github.sha }}
         run: |
           set -euo pipefail
 
           # Pull the feature branch into local refs. The strict allowlist
           # in the previous step guarantees `$BRANCH` cannot start with `-`.
-          git fetch origin "$BRANCH"
+          if ! git fetch origin "$BRANCH"; then
+            # An earlier run that fetched a newer tip has already merged and
+            # deleted the branch: fine if this run's commit is in main.
+            # `ls-remote --exit-code` returns 2 only when the ref is absent,
+            # so a transport error still fails the run.
+            ls_rc=0
+            git ls-remote --exit-code --heads origin "refs/heads/$BRANCH" >/dev/null || ls_rc=$?
+            if [ "$EVENT" = "push" ] && [ "$ls_rc" -eq 2 ]; then
+              git fetch --no-tags origin main
+              if git merge-base --is-ancestor "$PUSHED_SHA" origin/main; then
+                echo "::notice::$BRANCH is gone and $PUSHED_SHA is already in main; nothing to do."
+                exit 0
+              fi
+            fi
+            echo "::error::could not fetch $BRANCH and its commit is not known to be in main."
+            exit 1
+          fi
+
+          # Delete the branch only if it still points at the commit merged
+          # here. A push that lands in between keeps the branch, and its own
+          # run merges it (a plain delete would drop that commit).
+          TIP="$(git rev-parse "origin/$BRANCH")"
+          delete_branch() {
+            git push --force-with-lease="refs/heads/$BRANCH:$TIP" origin ":refs/heads/$BRANCH" || true
+          }
 
           # Case 1 — fast-forward. Feature branch is a strict descendant
           # of main. This is the common path when no other work landed
@@ -145,7 +171,7 @@
             echo "::notice::origin/$BRANCH fast-forwards from main; FF merge."
             git merge --ff-only "origin/$BRANCH"
             git push origin main
-            git push origin --delete "$BRANCH" || true
+            delete_branch
             echo "Merged $BRANCH into main (fast-forward); deleted feature branch."
             exit 0
           fi
@@ -156,7 +182,7 @@
           # delete the feature branch.
           if git merge-base --is-ancestor "origin/$BRANCH" main; then
             echo "::notice::origin/$BRANCH is already in main; deleting feature branch."
-            git push origin --delete "$BRANCH" || true
+            delete_branch
             echo "Deleted feature branch $BRANCH (already merged)."
             exit 0
           fi
@@ -170,7 +196,7 @@
           echo "::warning::main advanced since $BRANCH was created; attempting merge commit."
           if git merge --no-edit -m "Auto-merge $BRANCH into main" "origin/$BRANCH"; then
             git push origin main
-            git push origin --delete "$BRANCH" || true
+            delete_branch
             echo "Merged $BRANCH into main (merge commit); deleted feature branch."
             exit 0
           fi
@@ -182,7 +208,7 @@
             if python3 tools/merge_state.py resolve; then
               git commit -m "Auto-merge $BRANCH into main (state files merged structurally by tools/merge_state.py)"
               git push origin main
-              git push origin --delete "$BRANCH" || true
+              delete_branch
               echo "Merged $BRANCH into main (merge commit + structural state merge); deleted feature branch."
               exit 0
             fi
@@ -223,6 +249,6 @@
           # All conflicts auto-resolved — complete the merge.
           git commit -m "Auto-merge $BRANCH into main (auto-resolved: state/* → ours, sources/sources.json → theirs)"
           git push origin main
-          git push origin --delete "$BRANCH" || true
+          delete_branch
           echo "Merged $BRANCH into main (merge commit + auto-resolution); deleted feature branch."
           exit 0
--- a/.github/workflows/deploy-site.yml
+++ b/.github/workflows/deploy-site.yml
@@ -29,13 +29,16 @@
       - "prompts/**"
       - "README.md"
       - "site/**"
+      - "config/**"
+      - "attack/**"
+      - "tools/**"
+      - "threat-model/**"
       - ".github/workflows/deploy-site.yml"
   # Routine pushes go through auto-merge-claude.yml, whose `git push origin
   # main` uses GITHUB_TOKEN — and pushes by GITHUB_TOKEN do not retrigger
   # other workflows. Chain explicitly via workflow_run instead.
   # No `branches:` filter — that would scope to the auto-merge run's branch
-  # (claude/*), but we want any successful auto-merge to trigger us; the
-  # job-level `if:` gates on conclusion=success.
+  # (claude/*), but we want every finished auto-merge to trigger us.
   workflow_run:
     workflows:
       - "Auto-merge claude/* branches to main"
@@ -45,18 +48,17 @@
 permissions:
   contents: write
 
-# Pages allows only one in-flight deploy at a time. Cancel pending runs
-# in favour of the newest commit so the live site converges on `main`.
-concurrency:
-  group: pages
-  cancel-in-progress: true
-
 jobs:
   build-and-deploy:
     runs-on: ubuntu-latest
-    # When chained from auto-merge, only deploy if that run succeeded.
-    # All other triggers (push, workflow_dispatch) always run.
-    if: ${{ github.event_name != 'workflow_run' || github.event.workflow_run.conclusion == 'success' }}
+    # No `if:` on the auto-merge conclusion: the job always builds the current
+    # `main`, so deploying after a failed merge is harmless. A skipped run
+    # used to cancel the in-flight deploy and leave the site stale.
+    # Pages allows only one in-flight deploy at a time. Cancel older runs
+    # in favour of the newest so the live site converges on `main`.
+    concurrency:
+      group: pages
+      cancel-in-progress: true
     steps:
       - name: Clone repo (shell-only, no Actions)
         env:
```
