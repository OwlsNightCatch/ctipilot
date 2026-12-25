# Operator patch: fire watch

The routine token cannot push workflow files. Apply from the repo root on a fresh `main`:

```bash
awk '/^```diff$/{f=1;next} /^```$/{f=0} f' work/platform-review-2026-12-25/operator-fire-watch.patch.md | git apply
```

It is independent of `operator-workflow.patch.md`. Apply them in any order.

What it does:

- Adds `.github/workflows/fire-watch.yml`. Every six hours, or by hand, it reads the name of the newest intel run record on `main`. The run turns red when that fire started longer ago than the threshold.
- Threshold in hours: the manual run's input, else the repository variable `FIRE_MAX_AGE_HOURS`, else 36. Set 1.5 to 2 times your interval: keep 36 for a daily fire, set 12 for four a day. Raise it before a planned pause, or disable the workflow.
- A stopped routine shows within the threshold plus about six hours. Each further check fails too, so expect up to four mails a day until a fire lands.
- It also fails when `main` holds no intel record or the threshold is not a whole number.
- It uses read permission only, no third-party action and no secret you configure. It reads with the job's own token, so it also works in a private fork.

GitHub sends the mail for a scheduled run to the person who last edited the schedule, so commit the patch with your own account and keep Actions mails on in your notification settings.

Tested: the diff block extracted with the command above passes `git apply --check`, applies in an empty repository and parses as YAML with `contents: read` as its only permission. Both script steps pass `bash -n` and ran against a local copy of the real `main` (the fetch takes 1.1 MB). The newest fire was 10 h old: green at 36 h, red at 1 h. With a simulated clock, 35 h after that fire is green and 37 h is red. A bad threshold and a `main` without records are red. Not tested: a run on GitHub itself, the repository variable and the mail. After you push, start the workflow once by hand with `max_age_hours` 1 to see the red run.

```diff
--- /dev/null
+++ b/.github/workflows/fire-watch.yml
@@ -0,0 +1,71 @@
+name: Fire watch
+
+# Alarm for a dead routine: nothing else notices when no intel fire runs.
+# Reads the newest `runs/<date>/<run-id>-intel.md` name on `main` and fails
+# when that fire started longer ago than the threshold. GitHub mails a failed
+# scheduled run, so the red run is the alarm. It writes nothing.
+#
+# Threshold in hours, first one set wins: the manual run's input, the
+# repository variable FIRE_MAX_AGE_HOURS (Settings, Secrets and variables,
+# Actions, Variables), else 36. Set it to 1.5 to 2 times the fire interval,
+# with room for the fire's own run time: 36 for a daily fire, 12 for four a day.
+#
+# Shell-only (no third-party Actions) per the repo's policy.
+
+on:
+  schedule:
+    # Every six hours. This is how often the check runs, not how often fires do.
+    - cron: "17 */6 * * *"
+  workflow_dispatch:
+    inputs:
+      max_age_hours:
+        description: "Threshold in hours (empty: FIRE_MAX_AGE_HOURS, else 36)"
+        required: false
+        default: ""
+
+permissions:
+  contents: read
+
+concurrency:
+  group: fire-watch
+  cancel-in-progress: true
+
+jobs:
+  watch:
+    runs-on: ubuntu-latest
+    timeout-minutes: 10
+    steps:
+      # File names are enough: no blobs, no working tree. The job's own
+      # read-only token lets the same file work in a private fork.
+      - name: Fetch the tree of main
+        env:
+          GH_TOKEN: ${{ github.token }}
+          REPO: ${{ github.repository }}
+        run: |
+          set -euo pipefail
+          git init -q .
+          git remote add origin "https://x-access-token:${GH_TOKEN}@github.com/${REPO}.git"
+          git fetch -q --no-tags --depth=1 --filter=blob:none origin main
+
+      - name: Check the age of the newest intel fire
+        env:
+          MAX_AGE_HOURS: ${{ inputs.max_age_hours || vars.FIRE_MAX_AGE_HOURS || '36' }}
+        run: |
+          set -euo pipefail
+          if ! [[ "$MAX_AGE_HOURS" =~ ^[1-9][0-9]{0,3}$ ]]; then
+            echo "::error::the threshold must be a whole number of hours from 1 to 9999."
+            exit 1
+          fi
+          files="$(git ls-tree -r --name-only origin/main -- runs/)"
+          last="$(grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{4}Z-intel\.md$' <<<"$files" | sort | tail -n 1 || true)"
+          if [ -z "$last" ]; then
+            echo "::error::no intel run record under runs/ on main."
+            exit 1
+          fi
+          started="$(date -u -d "${last:0:10} ${last:11:2}:${last:13:2}" +%s)"
+          age=$(( $(date +%s) - started ))
+          echo "Newest intel fire: ${last%.md}, $(( age / 3600 )) h ago (threshold ${MAX_AGE_HOURS} h)."
+          if [ "$age" -gt $(( MAX_AGE_HOURS * 3600 )) ]; then
+            echo "::error::no intel fire for $(( age / 3600 )) h (threshold ${MAX_AGE_HOURS} h). Newest: ${last%.md}. Check the routine and its last session."
+            exit 1
+          fi
```
