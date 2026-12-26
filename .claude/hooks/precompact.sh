#!/usr/bin/env bash
# .claude/hooks/precompact.sh: PreCompact hook (2026-12-02)
#
# Its stdout becomes instructions for the compaction summary. A pipeline
# fire keeps its working state on disk (work/<run-id>/, the run record, the
# entries), so the summary only needs what is not on disk yet and a pointer
# back to the prompt section that governs the next step: the prompt text
# read at the start of the fire does not survive a compaction.
#
# Best-effort: never blocks the compaction (always exit 0).

REPO_ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
cd "$REPO_ROOT" || exit 0

# The fire that runs in this container (Phase 0 writes main.started_at). A clone
# also carries the files of past fires, so an id counts only when its date is one
# of the last two days and git does not track it yet, or its run record still
# says the publication is pending. No match prints no line.
RUN_ID=""
DAYS="$(date -u +%F) $(date -u -d yesterday +%F 2>/dev/null)"
for f in $(ls -t work/*T*Z-*/main.started_at 2>/dev/null | head -5); do
    id=$(echo "$f" | cut -d/ -f2)
    case " $DAYS " in *" ${id%%T*} "*) ;; *) continue ;; esac
    if ! git ls-files --error-unmatch "$f" >/dev/null 2>&1 \
       || grep -q '^publish_status: pending' "runs/${id%%T*}/${id}.md" 2>/dev/null; then
        RUN_ID=$id; break
    fi
done

cat <<'EOF'
If this session is running a ctipilot pipeline fire (an intel run from prompts/cti-run.md or a quality audit from prompts/quality-audit.md), the summary must keep:
- the run id, its kind, RUN_DATE and STARTED, and the branch;
- the phase in progress and the exact next step, naming the prompt file and section heading that governs it;
- the entry ids this fire created or appended a changelog record to, and any entry edit made but not yet recorded with tools/entry_record.py;
- for the verifier loop: the iteration number, each completed iteration's role and verdict, the findings of the latest pass with the decision taken on each (applied, declined, partial) and which fixes are applied but not yet gated or re-verified;
- for an audit: which truth-pass and re-sweep findings are decided, which fixes are still owed, and the spawn budget used;
- every decision not yet written to a file, and any operator instruction given in the session.
Everything else is on disk: work/<run-id>/ (findings, digest, spawn briefs, scope and verification files, remediation.iter<N>.txt, budget.tsv, gate.log), runs/<date>/<run-id>.md and the entries. Say so in the summary instead of restating it.
The summary must end with this instruction to the agent: before the next action, re-read the governing prompt section from disk with `python3 tools/prompt_section.py <cti-run|quality-audit> "<heading>"` (it prints that section alone, from its heading to the next heading of its level, and `--list` names the headings) and the files the next step depends on, because the prompt text read earlier is not in the context any more.
EOF
if [ -n "$RUN_ID" ]; then
    echo "The fire running in this container is ${RUN_ID} (work/${RUN_ID}/)."
fi
exit 0
