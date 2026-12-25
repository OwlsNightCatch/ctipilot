# each variant on a fresh copy of the instance: which suites fail with ordinary values
set -u
export JINA_API_KEYS= JINA_API_KEY=
run() { # name
  local d=$1; cd $d; python3 tools/compose_prompts.py --write --quiet || echo "compose fails"
  for t in tools/test_*.py site/test_build.py; do python3 $t > /tmp/R2/o 2>&1 || { echo "[$2] FAIL $t"; grep -iE "FAIL|got |Error" /tmp/R2/o | cut -c1-260 | head -5; }; done; }
mk() { rm -rf /tmp/R2/v_$1; git clone -q /tmp/R2/down /tmp/R2/v_$1; cd /tmp/R2/v_$1; }
mk records; cp -r /tmp/R2/down/threat-model/. threat-model/; run $PWD records
mk surface; cp /tmp/R2/down/config/org-profile.yaml config/; run $PWD surface
mk ident; python3 - <<'E'
import sys;sys.path.insert(0,'tools')
import fork_sync as f
t=open('config/org-profile.yaml').read()
for p,v in {("organization","name"):"Example Bank AG",("organization","short_name"):"EXB",("organization","sector"):"finance",("organization","home_region"):"dach",("deployment","main_branch"):"trunk",("deployment","confirm"):"none"}.items(): t=f.set_value(t,p,v)
t=t.replace('    country: ""','    country: "AT"').replace('    languages: []','    languages: ["de"]')
open('config/org-profile.yaml','w').write(t)
b=open('config/branding.yaml').read()
for p,v in {("site","name"):"Bank CTI",("site","github_repo"):"",("site","url"):"https://cti.intra.example/"}.items(): b=f.set_value(b,p,v)
open('config/branding.yaml','w').write(b)
E
git diff --stat | tail -3; run $PWD ident
