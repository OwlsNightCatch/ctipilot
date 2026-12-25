set -euo pipefail

# Pull the feature branch into local refs. The strict allowlist
# in the previous step guarantees `$BRANCH` cannot start with `-`.
if ! git fetch origin "$BRANCH"; then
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

# Case 1 — fast-forward. Feature branch is a strict descendant
# of main. This is the common path when no other work landed
# on main during the routine's run.
if git merge-base --is-ancestor main "origin/$BRANCH"; then
  echo "::notice::origin/$BRANCH fast-forwards from main; FF merge."
  git merge --ff-only "origin/$BRANCH"
  git push origin main
  delete_branch
  echo "Merged $BRANCH into main (fast-forward); deleted feature branch."
  exit 0
fi

# Case 2 — already merged. Feature branch tip is an ancestor
# of main (e.g. PR-merged via the GitHub UI without deleting
# the branch, or a re-push of already-landed work). Just
# delete the feature branch.
if git merge-base --is-ancestor "origin/$BRANCH" main; then
  echo "::notice::origin/$BRANCH is already in main; deleting feature branch."
  delete_branch
  echo "Deleted feature branch $BRANCH (already merged)."
  exit 0
fi

# Case 3 — main advanced. Both branches have unique commits.
# Try a regular merge (creates a merge commit). Most routine
# runs touch disjoint paths (entries/<date>/<slug>.md and
# runs/<date>/<run-id>.md are unique per run; state JSON and
# registry appends are usually at non-overlapping positions),
# so git's auto-merge resolves cleanly.
echo "::warning::main advanced since $BRANCH was created; attempting merge commit."
if git merge --no-edit -m "Auto-merge $BRANCH into main" "origin/$BRANCH"; then
  git push origin main
  delete_branch
  echo "Merged $BRANCH into main (merge commit); deleted feature branch."
  exit 0
fi

# Conflict — resolve the shared state files structurally (see the
# header). merge_state.py exits 0 when every conflicted path is
# resolved; otherwise it leaves the rest in the index and lists them.
if [ -f tools/merge_state.py ]; then
  if python3 tools/merge_state.py resolve; then
    git commit -m "Auto-merge $BRANCH into main (state files merged structurally by tools/merge_state.py)"
    git push origin main
    delete_branch
    echo "Merged $BRANCH into main (merge commit + structural state merge); deleted feature branch."
    exit 0
  fi
  echo "::error::Merge conflict that tools/merge_state.py could not resolve; resolve manually."
  git diff --name-only --diff-filter=U
  git merge --abort || true
  exit 1
fi

# Legacy fallback (merge_state.py not present on either side).
UNRESOLVED=""
while IFS= read -r conflict_path; do
  [ -z "$conflict_path" ] && continue
  case "$conflict_path" in
    state/cves_seen.json|state/source_health.json|entities/registry.yaml)
      echo "::notice::auto-resolving $conflict_path with --ours (routine's fresh state)"
      git checkout --ours -- "$conflict_path"
      git add -- "$conflict_path"
      ;;
    sources/sources.json)
      echo "::notice::auto-resolving $conflict_path with --theirs (main's curated sources)"
      git checkout --theirs -- "$conflict_path"
      git add -- "$conflict_path"
      ;;
    *)
      UNRESOLVED="${UNRESOLVED}${conflict_path}"$'\n'
      ;;
  esac
done < <(git diff --name-only --diff-filter=U)

if [ -n "$UNRESOLVED" ]; then
  echo "::error::Merge conflict in paths outside the auto-resolution rules; resolve manually."
  printf '%s' "$UNRESOLVED"
  git merge --abort || true
  exit 1
fi

# All conflicts auto-resolved — complete the merge.
git commit -m "Auto-merge $BRANCH into main (auto-resolved: state/* → ours, sources/sources.json → theirs)"
git push origin main
delete_branch
echo "Merged $BRANCH into main (merge commit + auto-resolution); deleted feature branch."
exit 0
