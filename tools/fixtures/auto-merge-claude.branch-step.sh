set -euo pipefail
if [ -n "${INPUT_BRANCH:-}" ]; then
  BRANCH="$INPUT_BRANCH"
else
  BRANCH="$REF_BRANCH"
fi
# Strict allowlist for the branch name — must be `claude/<token>`
# where token is alphanumeric + `-` `_` `.` `/`. Anything else
# is rejected loudly. This is defence-in-depth: branch names with
# shell metacharacters cannot have come from the routine, but a
# workflow_dispatch caller could attempt one.
case "$BRANCH" in
  claude/*) ;;
  *)
    echo "refused: branch '$BRANCH' is not under claude/" >&2
    exit 1
    ;;
esac
if printf '%s' "$BRANCH" | grep -qE '[^A-Za-z0-9._/-]'; then
  echo "refused: branch '$BRANCH' contains disallowed characters" >&2
  exit 1
fi
echo "name=$BRANCH" >> "$GITHUB_OUTPUT"
