import json,glob,yaml,re
N=[];D=[]
def ids(s): return re.findall(r'S\d[#.]\d+',s)
for f in sorted(glob.glob('work/2026-12*/triage.json')):
    run=f.split('/')[1]; t=json.load(open(f))
    if run in('2026-12-02T0355Z-intel','2026-12-02T1611Z-intel','2026-12-24T0355Z-intel'): continue
    def add(L,i,txt): 
        for q in ids(i)[:1]: L.append((run,q.replace('.','#'),txt))
    for k in ('published_new','published','new','publish','candidates'):
        v=t.get(k)
        if not v: continue
        for x in (v.items() if isinstance(v,dict) else v):
            if isinstance(x,tuple) or isinstance(x,list): i,b=x[0],x[1]
            else: i=x.get('src') or x.get('item') or x.get('items') or x.get('id'); b=x
            disp=b.get('disposition','new') if isinstance(b,dict) else 'new'
            if disp.startswith('new'): add(N,i,(b.get('title') or b.get('entry') or '')+' | '+str(b.get('priority')))
            elif disp.startswith('drop'): add(D,i,str(b.get('title',''))+' | '+str(b.get('reason') or b.get('note') or b.get('why')))
    for k in ('dropped','drops'):
        v=t.get(k)
        if not v: continue
        for x in (v.items() if isinstance(v,dict) else v):
            if isinstance(x,str): add(D,x,x)
            elif isinstance(x,(tuple,list)): add(D,x[0],str(x[1]))
            else: add(D,x.get('src') or x.get('item') or '',str(x.get('title',''))+' | '+str(x.get('reason')))
json.dump({'N':N,'D':D},open('/tmp/ac-C/pop.json','w'),indent=0)
print(len(N),len(D))
for i,x in enumerate(N): print('N',i,x[0][5:10],x[1],x[2][:110])
for i,x in enumerate(D): print('D',i,x[0][5:10],x[1],x[2][:210])
