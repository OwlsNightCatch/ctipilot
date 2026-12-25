import yaml,glob,re,json,collections
R='/home/user/ctipilot/'
S=R+'work/platform-review-2026-12-25/scratch/L9/'
fires=sorted(f.split('/')[-1][:-3] for f in glob.glob(R+'runs/2026-12-*/*-intel.md') if f.split('/')[-1]>='2026-12-11')
claims=collections.defaultdict(lambda: collections.Counter()); tot=collections.Counter(); first=collections.Counter()
for r in fires:
    seen=set()
    fs=[f for f in glob.glob(R+f'work/{r}/scope.iter*.yaml')]
    for f in fs:
        d=yaml.safe_load(open(f))
        for c in d.get('claims') or []:
            k=(re.search(r'iter(\d+)',f).group(1),c['claim_id'])
            if k in seen: continue
            seen.add(k)
            claims[r][c.get('entry') or '-']+=1; tot[r]+=1
            if '.iter1.' in f or 'iter1.yaml' in f: first[r]+=1
json.dump({r:dict(c) for r,c in claims.items()},open(S+'claims.json','w'))
T=collections.Counter()
for r in fires:
    t=open(R+f'retros/{r[:10]}/{r}.md').read().split('---\n')[1]
    m=re.search(r'^  usage:\n((?:    .*\n)+)',t,re.M); u=yaml.safe_load(m.group(1)) if m else {}
    a=collections.Counter()
    for x in u.get('by_agent') or []:
        n=x['name']; g='S' if re.match(r'S\d|DR',n) else 'main' if n=='main' else 'verify'
        a[g]+=x['cost_usd_est']; T[g]+=x['cost_usd_est']
    T['fires']+=bool(u)
    print(r,'claims',tot[r],'iter1',first[r],'cost',u.get('cost_usd_est'),dict(a))
print(sum(tot.values()),sum(first.values()),dict(T))
