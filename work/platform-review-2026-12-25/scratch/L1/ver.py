import json,glob,re,os,yaml,collections
rows=[];sw=[0]*8
R=collections.defaultdict(lambda:[0,0,0,0,0,0,0]) # role: passes,claims,cost,counted,low,shards
for f in sorted(glob.glob('work/2026-12-*/usage.json')):
    if f<'work/2026-12-10': continue
    d=json.load(open(f)); base=os.path.dirname(f); its=collections.defaultdict(list)
    for a in d['agents']:
        m=re.match(r'verify\.iter(\d+)(?:\.s(\d+))?',a['name'])
        if m: its[int(m[1])].append((a,m[2]))
    out=[]
    for i,l in sorted(its.items()):
        c=n=ok=bad=low=norm=0; role='?'; why={}
        for a,s in l:
            p=f"{base}/scope.iter{i}"+(f".s{s}" if s else '')+'.yaml'
            if not os.path.exists(p): p=f"{base}/claims.iter{i}.yaml"
            h=open(p).read(3000) if os.path.exists(p) else ''
            r=re.search(r'# role: (\S+)',h); role=r[1] if r else role
            ns=re.search(r'# in_shard: (\d+)',h) or re.search(r'# in_scope: (\d+)',h); n+=int(ns[1]) if ns else 0
            w=re.search(r'# why: (.*)',h)
            fp=f"{base}/verification.iter{i}"+(f".s{s}" if s else '')+'.findings.yaml'
            if os.path.exists(fp):
                try: fs=yaml.safe_load(open(fp)) or []
                except Exception as e: fs=[]
                if isinstance(fs,dict): fs=fs.get('findings',[])
                for x in fs:
                    if 'low confidence' in json.dumps(x).lower(): low+=1
                    elif 'advisory' in json.dumps(x).lower() or 'pre-existing' in json.dumps(x).lower(): low+=1
                    else: norm+=1
            c+=a['cost_usd_est']
            for j,k in enumerate(['calls','cache_write','cache_read','output','thinking','prefix','peak']): sw[j]+=a.get(k,0)
            sw[7]+=1
        out.append(f"i{i} {role} sh{len(l)} cl{n} ${c:.1f} f{norm}+{low}")
        k=('A ' if 'audit' in f else 'I ')+role; x=R[k]; x[0]+=1;x[1]+=n;x[2]+=c;x[3]+=norm;x[4]+=low;x[5]+=len(l)
    print(f[5:21],' | '.join(out))
for k,x in R.items(): print(k,'iters',x[0],'shards',x[5],'claims',x[1],'$%.1f'%x[2],'$/claim %.3f'%(x[2]/max(1,x[1])),'$/shard %.2f'%(x[2]/x[5]),'counted',x[3],'low',x[4],'$/counted %.2f'%(x[2]/max(1,x[3])))
print([round(v/sw[7]) for v in sw[:7]],'per pass n=',sw[7])
