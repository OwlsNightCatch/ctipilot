import re,json,sys
exec(open('gen.py').read().split("overrides={}")[0])
rows=json.load(open('rows.json'))
ent=sys.argv[1]
def dist(text):
    ws=re.findall(r"[A-Za-zÀ-ÿ0-9][A-Za-zÀ-ÿ0-9'\-\.]+",text)
    out=set()
    for w in ws:
        w2=w.strip(".'-")
        if len(w2)<3: continue
        if any(ch.isdigit() for ch in w2) or w2[0].isupper(): out.add(w2.lower())
    return out
out=[]
for r in rows:
    if not r['passage'].startswith('(no passage') or not r['_entry'].startswith(ent): continue
    c=[x for x in claims if x['claim_id']==r['claim_id']][0]
    urls=c.get('urls') or []
    cand=urls or [u for u,pv in pages.items() if r['claim_id'] in (pv.get('claims') or []) or r['claim_id'] in (pv.get('also') or [])]
    ds=dist(c['text'])-{'the','publica','pk','softech'} if False else dist(c['text'])
    bs=0;bp=None;bu=None
    for u in cand:
        t=pagetext.get(u,'')
        for ln in t.split('\n'):
            ln=ln.strip()
            if len(ln)<30 or ln.startswith('<!--') or ln.startswith('['): continue
            segs=[ln] if len(ln)<400 else [s for s in re.split(r'(?<=[\.\!\?])\s+',ln) if len(s)>=25]
            for s in segs:
                low=s.lower()
                sc=sum(1 for d in ds if d in low)+len(set(toks(c['text']))&set(toks(s)))*0.5
                if sc>bs: bs=sc;bp=s;bu=u
    out.append((r['claim_id'],c['surface'][:18],c['text'][:170].replace('\n',' '),(bu or '')[-40:],round(bs,1),(bp or '')[:190].replace('\n',' ')))
for o in out: print(' | '.join(str(x) for x in o)); print()
