# the blocker once more, end to end: named organization + surface, the real gate command
export JINA_API_KEYS= JINA_API_KEY=
rm -rf /tmp/R2/g && git clone -q /tmp/R2/down /tmp/R2/g && cd /tmp/R2/g
python3 - <<'E'
import sys;sys.path.insert(0,'tools'); import fork_sync as f
p='config/org-profile.yaml'; t=f.set_value(open(p).read(),("organization","name"),"Example Bank AG")
i=t.index('attack_surface:\n  reviewed: ""'); e="  services: []\n"; j=t.index(e,i)+len(e)
t=t[:i]+'attack_surface:\n  reviewed: "2026-12-20"\n  components:\n    - class: "network-edge"\n      name: "Zed Gateway"\n      vendor: "Zed"\n      exposure: "internet-facing"\n      criticality: "high"\n  suppliers: []\n  services: []\n'+t[j:]
open(p,'w').write(t)
E
python3 tools/compose_prompts.py --write --quiet && python3 tools/check_run.py --all --no-link-check 2>&1 | tail -6; echo "exit ${PIPESTATUS[0]}"
