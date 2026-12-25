import sys,glob,yaml; sys.path[:0]=['/home/user/ctipilot/tools','/home/user/ctipilot/site']
import findings_close as fc
from pathlib import Path
from collections import Counter
for rid in ('2026-12-03T0355Z-intel','2026-12-25T1220Z-replay'):
    w=Path('/home/user/ctipilot/work')/rid; print('##',rid,len(list((w/'quote-bodies').glob('*'))))
    for f in sorted(w.glob('findings.*.yaml')):
        try: its=[x for x in yaml.safe_load(f.read_text())['items'] if isinstance(x,dict)]
        except Exception as e: print(f.name,'ERR'); continue
        wp=[x for x in its if x.get('borderline') is not True]
        k=Counter(str(c.get('kind')) for x in wp for c in x.get('claims') or [] if isinstance(c,dict))
        have=sum(any(str(c.get('kind')) in fc.RESPONDER_KINDS for c in x.get('claims') or [] if isinstance(c,dict)) for x in wp)
        m=fc.missing_kinds(w,its); print(f.name,'items',len(its),'will-publish',len(wp),'with a responder row',have,'warned',len(m),dict(k.most_common(7)))
        for l in m: print('   ',l[:900])
