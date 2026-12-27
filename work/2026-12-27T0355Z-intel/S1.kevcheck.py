import re,glob,sys,subprocess
ids=set(); where={}
for f in glob.glob('entries/2026-1[012]-*/*.md')+glob.glob('entries/2026-09-*/*.md'):
    s=open(f).read()
    fm=s.split('\n---',1)[0]
    cur=None
    for l in fm.split('\n'):
        m=re.match(r'\s*-\s*id:\s*(CVE-\d{4}-\d+)',l)
        if m: cur=m.group(1); continue
        m=re.match(r'\s*status:\s*\[(.*)\]',l)
        if m and cur:
            if 'cisa-kev' in m.group(1): ids.add(cur); where.setdefault(cur,[]).append(f)
open('work/2026-12-27T0355Z-intel/S1.kevids.txt','w').write(' '.join(sorted(ids)))
print(len(ids))
