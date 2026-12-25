import sys,re
sys.path.insert(0,'work/platform-review-2026-12-25/scratch/L2')
from load import *
def norm(s): return re.findall(r"\w+",str(s).lower())
def grams(w,n): return {tuple(w[i:i+n]) for i in range(len(w)-n+1)}
S=sys.argv[1]; dbg=len(sys.argv)>2
T=collections.Counter()
for rid in fires(S):
    sc=scope(rid,1); base={str(c['claim_id']):c for c in (y(W/rid/'claims.iter1.yaml') or {}).get('claims') or []}
    cl_=list(sc.values())
    for c in cl_: c['urls']=c.get('urls') or base.get(str(c['claim_id']),{}).get('urls') or []; c['claim_id']=str(c['claim_id'])
    txt=cl.sheet_text(cl_,cl.research_rows(W/rid))
    blocks={b.split('\n',1)[0].strip():b for b in txt.split('\n## ')[1:]}
    rest={cl_[i]['claim_id']:cl_[i] for i in cl._sheet_fields(cl_)}
    r=collections.Counter()
    for f in finds(rid,1):
        if f['adv'] or f.get('code') not in TRUTH or f['klass'] not in('modality','scope'): continue
        ids=[i for i in f['cids'] if i in rest]
        if not ids: continue
        r['n']+=1; r[f['klass']]+=1
        s=str(f.get('summary')); tg=norm(' '.join(rest[i]['text'] for i in ids))
        qs=re.findall(r"['\"“‘]([^'\"”’]{9,}(?:'[a-z][^'\"”’]*)*)['\"”’]",s)
        b=blocks.get(rest[ids[0]]['entry'],''); src=norm(' '.join(l for l in b.split('\n') if l.startswith('  [')))
        best=0;any_=False
        for q in qs:
            w=norm(q); n=min(3,len(w))
            g=grams(w,n)-grams(tg,n)
            if not g: continue
            any_=True; best=max(best,len(g&grams(src,n))/len(g))
        lines=b.split('\n'); refs=set()
        for l in lines:
            if l.startswith('- ') and any(rest[i]['text'] in l for i in ids):
                m=re.search(r'\[([\d, ]+)\]$',l); refs|=set(m.group(1).split(', ')) if m else set()
        near=norm(' '.join(l for l in lines if re.match(r'  \[(\d+)\]',l) and re.match(r'  \[(\d+)\]',l).group(1) in refs))
        nb=0
        for q in qs:
            w=norm(q); n=min(3,len(w)); g=grams(w,n)-grams(tg,n)
            if g: nb=max(nb,len(g&grams(near,n))/len(g))
        if nb>=.6: r['near']+=1; r['near_'+f['klass']]+=1
        r['noquote' if not any_ else 'shown' if best>=.6 else 'absent']+=1
        if best>=.6: r['shown_'+f['klass']]+=1
        if dbg and best<.6: print('  -',f['klass'],any_,round(best,2),rest[ids[0]]['surface'],'|',s[:330])
    T.update(r); print(rid[:10],'KB',round(len(txt)/1024,1),dict(r))
print('near rate',round(T['near']/max(1,T['n']),2), 'rate',round(T['shown']/max(1,T['n']),2),'of quoted',round(T['shown']/max(1,T['shown']+T['absent']),2))
