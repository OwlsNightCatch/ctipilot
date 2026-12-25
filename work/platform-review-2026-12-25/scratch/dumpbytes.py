import sys,yaml,glob,importlib.util; sys.path[:0]=['/home/user/ctipilot/tools','/home/user/ctipilot/site']
import claim_ledger as cl
sp=importlib.util.spec_from_file_location('h','/home/user/ctipilot/work/platform-review-2026-12-25/scratch/C/claim_ledger_head.py'); h=importlib.util.module_from_spec(sp); sp.loader.exec_module(h)
import verify_close as vc
from pathlib import Path
for rid in ('2026-12-23T0355Z-intel','2026-12-24T0355Z-intel','2026-12-25T0355Z-intel'):
    a=b=0
    for f in sorted(glob.glob(f'/home/user/ctipilot/work/{rid}/scope.iter1*.yaml')):
        d=yaml.safe_load(open(f))['claims']
        for c in d: c.setdefault('urls',[])
        o=h._dump(d,{'role':'first'},bodies={}); n=cl._dump(d,{'role':'first'},bodies={})
        a+=len(o.encode()); b+=len(n.encode())
        p=Path('/home/user/ctipilot/work/platform-review-2026-12-25/scratch/C')/(rid[:10]+'.'+Path(f).name); p.write_text(n)
        assert vc._scope(p)[0]==[str(c['claim_id']) for c in d] and len(vc._scope(p)[2])==len(d)
        assert [c['claim_id'] for c in yaml.safe_load(n)['claims']]==[c['claim_id'] for c in d]
    print(rid,a,b,f'{1-b/a:.1%}')
