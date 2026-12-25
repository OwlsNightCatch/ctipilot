import re,json,glob,collections,statistics,yaml,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('replay.py').read())
def hit(terms,s):
    s=(s or '').lower(); return any(re.search(r'(?<![a-z0-9])'+re.escape(t)+r'(?![a-z0-9])',s) for t in terms)
FIRES=sorted(claims)
new=[e for e in used if str(E[e][0]['run_id']) in FIRES]
recs=sum(1 for e in E for u in (E[e][0].get('updates') or []) if str(u.get('run_id')) in FIRES)
print('new entries',len(new),'update records by intel fires',recs)
total=sum(n for c in claims.values() for e,n in c.items())
def susp(fm): return 'suspected' in json.dumps(fm,default=str).lower()
B=[r for r in RULES if r[0]=='B']; C=[r for r in RULES if r[0]=='C']; A=[r for r in RULES if r[0]=='A']
def sim(rules,label):
    drop=[];keep=[];part=[];stale=[]
    for e in sorted(used):
        fm,_=E[e]; ms={r:match(r,fm['title']+' '+str(fm.get('headline')),fm.get('affected_products') or []) for r in rules}
        if not any(ms.values()): continue
        n=sum(c.get(e,0) for c in claims.values())
        if 'full' not in ms.values(): part.append((e,fm['priority'],n)); continue
        isnew=e in new
        if fm['priority'] in('critical','high') and exploited(fm): keep.append((e,fm['priority'],n))
        elif not isnew: stale.append((e,fm['priority'],n))
        else: drop.append((e,fm['priority'],n,exploited(fm)))
    s=sum(x[2] for x in drop); k=sum(x[2] for x in keep)
    print(f'\n[{label}] dropped new entries {len(drop)} checks {s} = {100*s/total:.1f}% of {total}; kept by exploited-critical/high guard {len(keep)} checks {k}; kept multi-product {len(part)}; existing entry kept true {len(stale)}')
    for n,l in (('DROP',drop),('GUARD',keep),('PARTIAL',part),('EXISTING',stale)):
        for x in l: print('  ',n,*x)
sim(A,'A'); sim(B,'B'); sim(C,'C stress'); sim(A+B,'A+B')
# items
for lab,rs in (('A',A),('B',B),('C',C),('A+B',A+B)):
    S={(i['rid'],i['id']) for i in items for r in rs if match(r,i['title'],i['products'])=='full'}
    chars=sum(i['chars'] for i in items if (i['rid'],i['id']) in S); 
    print(lab,'items',len(S),'of',len(items),f'{100*len(S)/len(items):.1f}%','findings chars',chars,f"{100*chars/sum(i['chars'] for i in items):.1f}%")
# first-pass size by priority/kind
g=collections.defaultdict(list)
for e in new:
    fm=E[e][0]; g[(fm['kind'],fm['priority'])].append(claims.get(str(fm['run_id']),{}) .get(e,0))
f1=collections.defaultdict(int)
for r in FIRES:
    seen=set()
    for f in glob.glob(R+f'work/{r}/scope.iter1*.yaml'):
        for c in yaml.safe_load(open(f)).get('claims') or []:
            if c['claim_id'] not in seen: seen.add(c['claim_id']); f1[c.get('entry')]+=1
by=collections.defaultdict(list)
for e in new: by[E[e][0]['priority']].append((f1[e],sum(c.get(e,0) for c in claims.values()),len(E[e][1].split('---\n',2)[2].split())))
for p,v in by.items(): print(p,len(v),'median first-pass claims',statistics.median(x[0] for x in v),'all checks',statistics.median(x[1] for x in v),'body words',statistics.median(x[2] for x in v))
# probe marks
mk=collections.Counter();tp=0
ex=[]
for r in FIRES:
    d=json.load(open(R+f'work/{r}/probe.json'))
    for sid,p in d['probes'].items():
        for it in p.get('items') or []:
            tp+=1
            for ru in A+B:
                if hit(RULES[ru][1],it.get('title')): mk[ru]+=1; ex.append((ru,sid,it['title'][:90]))
print('probe items',tp,'marked',sum(mk.values()),dict(mk))
json.dump(ex,open('probe_marks.json','w'))
# nexus drops
D=open('drops.txt').read().splitlines()
print('drop lines',len(D),'nexus/victim reasons',sum(bool(re.search(r'nexus|no Swiss|Swiss victim|public-sector victim|European public|constituency|public-body',d)) for d in D))
# region
print('new entries w/o CH/DACH/Europe/global region:',[(e,E[e][0]['regions']) for e in new if not set(E[e][0]['regions'])&{'switzerland','dach','europe','global'}])
# store wide
print('store',len(E))
for ru in RULES:
    c=collections.Counter(match(ru,E[e][0].get('title','')+' '+str(E[e][0].get('headline')),E[e][0].get('affected_products') or []) for e in E)
    crit=[e for e in E if E[e][0].get('priority')=='critical' and match(ru,E[e][0].get('title',''),E[e][0].get('affected_products') or [])=='full']
    print(ru,'full',c['full'],'partial',c['partial'],'critical full',len(crit))
