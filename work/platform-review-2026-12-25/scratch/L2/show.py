import sys; sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
since,klass,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
for rid in fires(since):
    sc=scope(rid,1)
    for f in finds(rid,1):
        if f['adv'] or f.get('code') not in TRUTH or f['klass']!=klass: continue
        c=next((sc[i] for i in f['cids'] if i in sc),{})
        print(f"[{rid[5:10]} {f['_n']} {str(f.get('entry'))[11:45]} {c.get('surface')}] TXT: {str(c.get('text') or f.get('url_or_quote'))[:230]} >> {str(f.get('summary'))[:n]}\n")
