import yaml,glob,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
S='/home/user/ctipilot/work/platform-review-2026-12-25/scratch/C/root'
jobs=set()
for rid in ('2026-12-23T0355Z-intel','2026-12-24T0355Z-intel','2026-12-25T0355Z-intel'):
    for f in glob.glob(f'{S}/work/{rid}/findings.S*.yaml'):
        for it in yaml.safe_load(open(f)).get('items') or []:
            if it.get('borderline') is True: continue
            jobs|={(rid,c['source_url']) for c in it.get('claims') or [] if str(c.get('source_url')).startswith('http')}
def go(j):
    try: return subprocess.run([sys.executable,f'{S}/tools/fetch_source.py','--run',j[0],'--max-chars','200','extract',j[1]],capture_output=True,timeout=90,cwd=S).returncode
    except subprocess.TimeoutExpired: return 'timeout'
with ThreadPoolExecutor(6) as ex: rc=list(ex.map(go,sorted(jobs)))
import collections; print(len(jobs),collections.Counter(rc))
