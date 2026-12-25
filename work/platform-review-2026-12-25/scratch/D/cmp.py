import json,re,sys
R={'critical':'C','high':'H','notable':'n','routine':'r'}
S='/home/user/ctipilot/work/platform-review-2026-12-25/scratch/D/'
for n,p in (('before',S+'index.html'),('after','/home/user/ctipilot/site/_site/index.html')):
    h=open(p).read(); bb=json.load(open('/home/user/ctipilot/site/_site/data/briefbook.json')); pr={e['id']:R[e['priority']] for e in bb['entries']}
    a=h.index('data-brief-timeline '); b=h.index('data-window-more'); 
    ids=lambda x:' '.join(pr[i] for i in re.findall(r'data-entry-id="([^"]+)"',x))
    print(n,'feed',ids(h[a:b]),'| tasks',ids(h[h.index('id="action-items"'):]))
es=json.load(open('/home/user/ctipilot/site/_site/data/briefbook.json'))['entries']
print(len(es),{k:sum(1 for e in es if e['guidance'][k]) for k in es[0]['guidance']})
import gzip
for n,p in(('before',S),('after','/home/user/ctipilot/site/_site/data/')):
  for f in ('briefbook.json','timeline.json'): d=open(p+f,'rb').read(); print(n,f,len(d),len(gzip.compress(d)))
