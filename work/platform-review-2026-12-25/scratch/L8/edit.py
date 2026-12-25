import sys
def sub(path, old, new, count=1):
    s=open(path).read()
    assert s.count(old)==count, (old, s.count(old))
    open(path,'w').write(s.replace(old,new))
a='p/b/.github/workflows/auto-merge-claude.yml'
sub(a, '''          BRANCH: ${{ steps.branch.outputs.name }}
        run: |''', '''          BRANCH: ${{ steps.branch.outputs.name }}
          EVENT: ${{ github.event_name }}
          PUSHED_SHA: ${{ github.sha }}
        run: |''')
sub(a, '''          git fetch origin "$BRANCH"

''', '''          if ! git fetch origin "$BRANCH"; then
            # An earlier run that fetched a newer tip has already merged and
            # deleted the branch: fine if this run's commit is in main.
            # `ls-remote --exit-code` returns 2 only when the ref is absent,
            # so a transport error still fails the run.
            ls_rc=0
            git ls-remote --exit-code --heads origin "refs/heads/$BRANCH" >/dev/null || ls_rc=$?
            if [ "$EVENT" = "push" ] && [ "$ls_rc" -eq 2 ]; then
              git fetch --no-tags origin main
              if git merge-base --is-ancestor "$PUSHED_SHA" origin/main; then
                echo "::notice::$BRANCH is gone and $PUSHED_SHA is already in main; nothing to do."
                exit 0
              fi
            fi
            echo "::error::could not fetch $BRANCH and its commit is not known to be in main."
            exit 1
          fi

          # Delete the branch only if it still points at the commit merged
          # here. A push that lands in between keeps the branch, and its own
          # run merges it (a plain delete would drop that commit).
          TIP="$(git rev-parse "origin/$BRANCH")"
          delete_branch() {
            git push --force-with-lease="refs/heads/$BRANCH:$TIP" origin ":refs/heads/$BRANCH" || true
          }

''')
s=open(a).read()
n=s.count('git push origin --delete "$BRANCH" || true'); print('deletes',n)
open(a,'w').write(s.replace('git push origin --delete "$BRANCH" || true','delete_branch'))
d='p/b/.github/workflows/deploy-site.yml'
sub(d,'''      - "site/**"
''','''      - "site/**"
      - "config/**"
      - "attack/**"
''')
sub(d,'''# Pages allows only one in-flight deploy at a time. Cancel pending runs
# in favour of the newest commit so the live site converges on `main`.
concurrency:
  group: pages
  cancel-in-progress: true

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    # When chained from auto-merge, only deploy if that run succeeded.
    # All other triggers (push, workflow_dispatch) always run.
    if: ${{ github.event_name != 'workflow_run' || github.event.workflow_run.conclusion == 'success' }}
    steps:''','''jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    # No `if:` on the auto-merge conclusion: the job always builds the current
    # `main`, so deploying after a failed merge is harmless. A skipped run
    # used to cancel the in-flight deploy and leave the site stale.
    # Pages allows only one in-flight deploy at a time. Cancel older runs
    # in favour of the newest so the live site converges on `main`.
    concurrency:
      group: pages
      cancel-in-progress: true
    steps:''')
sub(d,'''  # (claude/*), but we want any successful auto-merge to trigger us; the
  # job-level `if:` gates on conclusion=success.''','''  # (claude/*), but we want every finished auto-merge to trigger us.''')
