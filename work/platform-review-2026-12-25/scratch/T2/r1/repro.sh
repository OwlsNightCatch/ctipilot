#!/bin/bash
# two branches answer and sweep the same records, then merge
set -e
export JINA_API_KEYS= JINA_API_KEY=
D=$(mktemp -d); cd /home/user/ctipilot
tar cf - site tools config entities attack sources threat-model state/cves_seen.json .gitignore entries/2026-12-2* 2>/dev/null | tar xf - -C $D
[ -n "$OLD" ] && cp work/platform-review-2026-12-25/scratch/T2/r1/tools/merge_state.py $D/tools/
cd $D; mkdir -p threat-model/events work
cat > threat-model/events/EVT-2026-op.md <<'X'
---
id: EVT-2026-op
type: event
title: "Ended event"
status: upcoming
priority: medium
origin: operator
created_at: 2026-12-01
created_by: operator
review_by: 2027-03-01
starts: 2026-12-10
ends: 2026-12-12   # the last day
lead_days: 7
why: "A test event."
evidence: []
changes: []
---
X
git init -q -b main; git config user.email t@e; git config user.name t; git add -A; git commit -qm base
git checkout -q -b a; python3 tools/threat_model.py sweep --run-id 2026-12-25T0355Z-intel | tail -2; git commit -qam a
sleep 1
git checkout -q main; git checkout -q -b b; python3 tools/threat_model.py sweep --run-id 2026-12-25T1400Z-audit | tail -2; git commit -qam b
git merge a || true
python3 tools/merge_state.py resolve || echo "exit $?"
git status --short; tail -14 threat-model/events/EVT-2026-op.md; rm -rf $D
