"""What changed between two KB commits a day apart, for a sample of files (whole-day diff)."""
import json,subprocess,collections as C,sys
A,B=open('/tmp/v1/d23.sha').read().split()
def show(c,p):
    r=subprocess.run(['git','-C','/tmp/v1/kb','show',f'{c}:{p}'],capture_output=True,text=True)
    return json.loads(r.stdout) if r.returncode==0 else None
P=open('/tmp/v1/d23s.txt').read().split();c=C.Counter();ev=C.Counter()
for p in P:
    a,b=show(A,p),show(B,p)
    if a is None: c['added file']+=1;continue
    k=sorted(x for x in set(a)|set(b) if a.get(x)!=b.get(x))
    if 'opencve' in b and 'opencve' in a:
        n=len(b['opencve']['changes'])-len(a['opencve']['changes'])
        sub=sorted(x for x in b['opencve'] if a['opencve'].get(x)!=b['opencve'][x])
        if sub==['metrics'] and all(a['opencve']['metrics'][m]==b['opencve']['metrics'][m] for m in b['opencve']['metrics'] if m!='epss'): c['epss only']+=1
        elif not sub: c['no change in opencve key: '+','.join(k)]+=1
        else: c['content change, new change event' if n else 'content change, no event: '+','.join(sub)]+=1
        if n:
            for ch in b['opencve']['changes'][-n:]:
                for d in ch['data']: ev[d['type']]+=1
    else: c['stub']+=1
print(len(P));print(*c.most_common(),sep='\n');print(ev)
