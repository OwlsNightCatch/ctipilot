import sys,re,glob,json,collections,os
sys.path.insert(0,'site'); import content_model as cm
E=[e for e in cm.collect_entries()]
leg=set(json.load(open('state/legacy_review.json'))['entries'])
js=[e for e in E if '2026-07-01'<=e['id'][:10]<='2026-09-30' and e['id'] not in leg]
noaud=[e for e in js if not any('audit' in str(r.get('run_id')) for r in e.get('updates') or [])]
hc=[e for e in noaud if e.get('priority') in('high','critical')]
print(len(js),len(noaud),len(hc),collections.Counter(e['priority'] for e in hc),collections.Counter(e['id'][:7] for e in hc))
print('by run kind',collections.Counter('audit' in e['run_id'] for e in hc))
dirs=sorted(d for d in glob.glob('work/*-audit'))
txt={}
for d in dirs:
    for f in glob.glob(d+'/**/*',recursive=True):
        if os.path.isfile(f) and os.path.getsize(f)<3e6:
            b=os.path.basename(f)
            try: txt.setdefault(d,{})[b]=open(f,errors='ignore').read()
            except: pass
cl=collections.Counter(); per={}
for e in hc:
    s=e['id'].split('/')[1]
    for d in txt:
        for b,t in txt[d].items():
            if e['id'] in t:
                k=re.sub(r'\d+','N',b); cl[(d[5:15],k)]+=1; per.setdefault(e['id'],set()).add((d[5:15],k))
for k,v in sorted(cl.items()): 
    if v>=3: print(k,v)
print('no mention',len([e for e in hc if e['id'] not in per]))
