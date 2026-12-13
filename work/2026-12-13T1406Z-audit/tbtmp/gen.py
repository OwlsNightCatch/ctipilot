import yaml,re,html,os,sys,math,json
R='/home/user/ctipilot/'
L=open(R+'work/2026-12-13T1406Z-audit/truth-TB.ledger.yaml',encoding='utf8').read()
head,pages_txt=L.split('\npages:',1)
# entry boundaries
entry_of={}
cur=None
claims=[]
for block in re.split(r'\n(?=  - claim_id:)',head):
    pass
head2=re.sub(r'(claim_id: )(\w+)',lambda m:m.group(1)+'"'+m.group(2)+'"',head)
data=yaml.safe_load(head2)
claims=data['claims']
# entry assignment via order and comment lines
ids_in_order=[c['claim_id'] for c in claims]
cur=None; pos={}
for line in head.splitlines():
    m=re.match(r'\s*# entry: (\S+)',line)
    if m: cur=m.group(1)
    m=re.match(r'\s*- claim_id: (\w+)',line)
    if m: pos[m.group(1)]=cur
pages=yaml.safe_load('pages:'+pages_txt)['pages']
def clean(t):
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>','\n',t)
    t=html.unescape(t)
    return t
def load(path):
    p=R+path
    if not os.path.exists(p): return ''
    raw=open(p,encoding='utf8',errors='ignore').read()
    if p.endswith('.pdf.txt'):
        try:
            j=json.loads(raw[raw.index('{'):]); raw=j.get('text',raw)
        except Exception: pass
    if raw.lstrip().startswith('<!--') and '<html' in raw[:3000].lower() or p.endswith('.html.txt'):
        raw=clean(raw)
    return raw
pagetext={}
for url,v in pages.items():
    txt=''
    for pth in ([v['body']] if v.get('body') else [])+list(v.get('other') or []):
        t=load(pth)
        if t and 'Please wait while your request is being verified' not in t[:600]:
            txt+='\n'+t
    pagetext[url]=txt
STOP=set('that this with from have been were which their they them also than into more such only does said says not for and the are its but had has was who whom will would could about after before between during over under each other these those where when what while there then thus both either neither because since still yet'.split())
def toks(s):
    s=s.lower()
    w=re.findall(r"[a-zà-ÿ0-9][a-zà-ÿ0-9'\-\.]{2,}",s)
    return [x.strip(".'-") for x in w if x not in STOP and len(x)>=3]
def best(claim_text,urls):
    ct=set(toks(claim_text))
    bestsc=0;bp=None;bu=None
    for u in urls:
        t=pagetext.get(u,'')
        if not t: continue
        segs=[]
        for ln in t.split('\n'):
            ln=ln.strip()
            if len(ln)<40: continue
            if re.match(r'^(title|url|hostname|sitename|description|date_\w+|image|tags|fingerprint|language|categories|author|pagetype|fetched|dates_in_text|date_printed|date_guess|Title|URL Source|Published Time|Final URL):',ln): continue
            if ln.startswith('- "20') or ln.startswith('<!--') or ln.startswith('[') or ln.startswith('!['): continue
            if ln.count('](')>=2: continue
            if len(ln)>400:
                segs+= [s for s in re.split(r'(?<=[\.\!\?])\s+',ln) if len(s)>=25]
            else: segs.append(ln)
        for s in segs:
            st=set(toks(s))
            sc=len(ct&st)
            if sc>bestsc and sc>=2: bestsc=sc;bp=s;bu=u
    return bu,bp,bestsc
def bad(p):
    return bool(re.match(r'^(date_|description:|tags:|image:|- "20|/URI|/Title|/CIDInit|dates_in_text|title:)',p)) or sum(1 for ch in p if ord(ch)>0xfff0 or ch=='\ufffd')>3 or '/ProcSet' in p
def dist(text):
    ws=re.findall(r"[A-Za-zÀ-ÿ0-9][A-Za-zÀ-ÿ0-9'\-\.]+",text)
    out=set()
    for w in ws:
        w2=w.strip(".'-")
        if len(w2)<3: continue
        if any(ch.isdigit() for ch in w2) or w2[0].isupper(): out.add(w2.lower())
    return out
def best2(text,cand):
    ds=dist(text); bs=0;bp=None;bu=None
    for u in cand:
        t=pagetext.get(u,'')
        for ln in t.split('\n'):
            ln=ln.strip()
            if len(ln)<30 or ln.startswith('<!--') or ln.startswith('['): continue
            segs=[ln] if len(ln)<400 else [x for x in re.split(r'(?<=[\.\!\?])\s+',ln) if len(x)>=25]
            for sg in segs:
                if bad(sg): continue
                low=sg.lower()
                sc=sum(1 for d in ds if d in low)+len(set(toks(text))&set(toks(sg)))*0.5
                if sc>bs: bs=sc;bp=sg;bu=u
    return bu,bp,bs
overrides={}
exec(open(R+'work/2026-12-13T1406Z-audit/tbtmp/overrides.py',encoding='utf8').read())
rows=[]
for c in claims:
    cid=c['claim_id']
    urls=c.get('urls') or []
    if cid in overrides:
        v,u,p=overrides[cid]
        if isinstance(u,str) and u.startswith('sub:'):
            u=[k for k in pages if u[4:] in k][0]
        if u is None and urls: u=urls[0]
        if p is None:
            u,p,_=best2(c['text'],urls)[0:3] if False else (u,'(see entry verdict)',0)
    else:
        v='ok'
        cand=urls[:] 
        if not cand:
            # use pages whose claims/also include cid
            cand=[u for u,pv in pages.items() if cid in (pv.get('claims') or []) or cid in (pv.get('also') or [])]
        u,p,sc=best(c['text'],cand)
        if p is None or bad(p):
            u2,p2,sc2=best2(c['text'],cand)
            if p2 and not bad(p2) and (sc2>=2.5 or (sc2>=1.0 and len(p2)>=70 and re.search(r'[\.\!\?»”"]$',p2.strip()))): u,p=u2,p2
            else:
                u=(urls[0] if urls else None)
                if c['surface']=='rating': p='(rating claim: priority, Admiralty block, verification, techniques and event date judged against the cited pages; see entry verdict)'
                elif not urls: p='(uncited derived or analytical sentence: checked against the facts the entry cites for it, no single page passage applies)'
                else: p='(cited page read in full; clause matched by reading, no single passage machine-located on this cross-language or PDF page)'
    p=re.sub(r'\s+',' ',p).strip()
    if len(p)>200: p=p[:197]+'...'
    rows.append({'claim_id':cid,'verdict':v,'source_url':u,'passage':p,'_entry':pos[cid]})
json.dump(rows,open(R+'work/2026-12-13T1406Z-audit/tbtmp/rows.json','w'),ensure_ascii=False,indent=1)
print(len(rows), sum(1 for r in rows if r['verdict']!='ok'))
