import sys,yaml,re
t=open('/home/user/ctipilot/work/2026-12-27T1406Z-audit/truth-TB.ledger.yaml').read()
body=t.split('\nclaims:\n',1)[1].split('\npages:',1)[0]
chunks=re.split(r'^  # entry: ',body,flags=re.M)
chunks=[c for c in chunks if c.strip()]
want=int(sys.argv[1])
ch=chunks[want]
name,rest=ch.split('\n',1)
cl=yaml.safe_load(rest)
urls=[]
print('ENTRY',want,name)
for c in cl:
    u=c.get('urls') or []
    for x in u:
        if x not in urls: urls.append(x)
    us=','.join('U%d'%urls.index(x) for x in u)
    f='F' if c.get('fetch')=='fresh' else ''
    w='!' if c.get('why')=='unread-fix' else ''
    ex=''
    if c.get('cve_uncached'): ex+=' [cve_uncached]'
    if c.get('revision_bound'): ex+=' [revision_bound]'
    if c.get('mentions'): ex+=' MENTIONS:'+' || '.join(c['mentions'])[:600]
    print(w+c['claim_id'],'|',c.get('surface'),'|',us,f,'|',c.get('text'),ex)
for i,x in enumerate(urls): print('U%d'%i,x)
