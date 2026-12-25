"""Read-only replay of the settled rule on a past audit's truth ledgers."""
import sys,re,glob,json,collections,subprocess,time,functools
sys.path[:0]=['tools','site']; import claim_ledger as cl, content_model as cm
A=sys.argv[1]; work=cl.ROOT/'work'/A
ids={i for lp in work.glob('truth-T?.ledger.yaml') for i in cl._load_ids(lp)}
t0=time.time(); H=cl.readings(before=A,ids=ids); t1=time.time()
pages=functools.lru_cache(None)(lambda r: cl._page_rows(r)); now=pages(A)
base=(work/'base.sha').read_text().strip()
ent={}
def entry(eid):
    if eid not in ent:
        t=''
        for ref in (base,'HEAD'):
            r=subprocess.run(['git','show',f'{ref}:entries/{eid}.md'],capture_output=True,text=True)
            if r.returncode==0: t=r.stdout; break
        fm,body=cm.split_frontmatter(t); e={**cm.parse_yaml_subset(fm),'id':eid,'body':body}
        e['_labelled']=cl._labelled_texts(e); ent[eid]=e
    return ent[eid]
why=collections.Counter(); D=collections.Counter(); surf=collections.Counter(); sb=collections.Counter(); bad=[]; chg=[]; tot=0; alld=0; prio=collections.Counter()
for lp in sorted(work.glob('truth-T?.ledger.yaml')):
    v={str(r['claim_id']):r for r in cl._verdict_rows(lp.with_name(lp.name.replace('ledger','claims')))}
    eid='';c=None;C=[]
    for l in lp.read_text().splitlines():
        if m:=re.match(r'  # entry: (\S+)',l): eid=m[1]
        elif l=='pages:' or l.startswith('pages:'): break
        elif m:=cl._LEDGER_ID_RE.match(l): c={'claim_id':m[1],'entry':eid,'urls':[],'kind':'?','fetch':None}; C.append(c)
        elif m:=re.match(r'    (surface|text|urls|fetch|kind): (.*)$',l):
            try: c[m[1]]=json.loads(m[2])
            except ValueError: c[m[1]]=m[2]
    for c in C:
        e=entry(c['entry']); tot+=1
        ok,w=cl.settled_reason(c,e,H.get(c['claim_id'],[]),pages,now)
        vd=str(v.get(c['claim_id'],{}).get('verdict')); isbad=vd not in('ok','unreadable','None'); alld+=isbad
        k='SETTLED' if ok else w; why[k]+=1; D[k]+=isbad
        if w=='page changed': chg.append((w,c['claim_id'],c,isbad))
        if ok:
            s=re.sub(r'[\[ ].*','',c['surface'])+('' if c['urls'] else ' (nolink)'); surf[s]+=1; sb[s]+=isbad; prio[e.get('priority')]+=1
            if isbad: bad.append((c['entry'][:50],vd,c['surface'],c['text'][:140],w,str(v[c['claim_id']].get('passage'))[:300]))
CH=collections.Counter()
for lbl,cid,c,isbad in chg:
    run,last=H[cid][0][0],H[cid][0][1][-1]
    for u in (c['urls'] or [last['url']]):
        a,b=pages(run).get(u),now.get(u)
        if cl.same_page(a,b): continue
        ms=[m for m in cl._PAGE_MODES if m in (a or {}) and m in (b or {})]
        k='not in manifest then' if not a else 'no shared mode '+str(sorted(a))+str(sorted(b)) if not ms else (lambda x,y:'<=2%' if abs(x-y)<=.02*x else '<=10%' if abs(x-y)<=.1*x else '>10%')(int(a[ms[0]]['chars']),int(b[ms[0]]['chars']))
        CH[k,isbad]+=1; break
for k,n in CH.most_common(): print('   changed:',k,n)
print(A,'claims',tot,'defects',alld,'scan s',round(t1-t0,1))
for k in why: print(f'  {k}: {why[k]} claims, {D[k]} defects ({100*D[k]/why[k]:.1f}%)')
print({k:(surf[k],sb[k]) for k in surf},dict(prio))
for b in bad: print(b)
# where the review's own count (one ok by an earlier audit, one by an intel fire, cached page) goes under the shipped rule
L=collections.Counter(); LB=collections.Counter()
for lp in sorted(work.glob('truth-T?.ledger.yaml')):
    v={r['claim_id']:r.get('verdict') for r in cl._verdict_rows(lp.with_name(lp.name.replace('ledger','claims')))}
    eid='';c=None;C=[]
    for l in lp.read_text().splitlines():
        if m:=re.match(r'  # entry: (\S+)',l): eid=m[1]
        elif l.startswith('pages:'): break
        elif m:=cl._LEDGER_ID_RE.match(l): c={'claim_id':m[1],'entry':eid,'urls':[],'kind':'?','fetch':None}; C.append(c)
        elif m:=re.match(r'    (surface|text|urls|fetch|kind): (.*)$',l):
            try: c[m[1]]=json.loads(m[2])
            except ValueError: c[m[1]]=m[2]
    for c in C:
        rs=H.get(c['claim_id'],[]); A1=any(r.endswith('-audit') and any(x['verdict']=='ok' for x in xs) for r,xs in rs); F1=any(r.endswith('-intel') and any(x['verdict']=='ok' for x in xs) for r,xs in rs)
        if A1 and F1 and c['fetch']=='cache':
            ok,w=cl.settled_reason(c,entry(c['entry']),rs,pages,now); k='SETTLED' if ok else w
            L[k]+=1; LB[k]+=v.get(c['claim_id']) not in('ok','unreadable',None)
print('review count',sum(L.values()),sum(LB.values())); print({k:(L[k],LB[k]) for k in L})
u=json.load(open(work/'usage.json')); print('truth cost',sum(x['cost_usd_est'] for x in u['agents'] if 'truth' in x['name']), 'usd/claim',sum(x['cost_usd_est'] for x in u['agents'] if 'truth' in x['name'])/tot)
Q=collections.Counter()
for lbl,cid,c,isbad in chg:
    rs=[(r,[x for x in xs if not x['weak']]) for r,xs in H[cid]]
    for u in (c['urls'] or [rs[0][1][-1]['url'] if rs[0][1] else '']):
        if all(u not in pages(r) for r,_ in rs): Q[rs[0][0], 'tsv rows %d'%len(pages(rs[0][0])), 'link' if c['urls'] else 'nolink']+=1; break
print('no manifest row:',Q.most_common(8))
