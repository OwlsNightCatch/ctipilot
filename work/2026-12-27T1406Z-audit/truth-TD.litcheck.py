import json,re,glob,html,collections,subprocess
S="/home/user/ctipilot/work/2026-12-27T1406Z-audit"
bodies={}
for f in glob.glob(S+"/quote-bodies/*"):
    try:
        raw=open(f,errors="replace").read()
    except Exception: continue
    m=re.match(r'<!-- (\S+) -->',raw)
    if not m: continue
    u=m.group(1)
    txt=raw
    if f.endswith('.pdf.txt'):
        try: txt=json.loads(raw[raw.index('{'):])['text']
        except Exception: pass
    bodies.setdefault(u,[]).append(txt)
    bodies.setdefault(u,[]).append(html.unescape(re.sub(r'<[^>]+>',' ',txt)))
def norm(s): return re.sub(r'\s+',' ',s.replace('\\','').replace('**','').replace('`','')).strip()
rows=[]
for l in open(S+"/truth-TD.claims.yaml"):
    m=re.match(r'- \{claim_id: "(\w+)", verdict: (\w+), source_url: (null|".*?"), passage: (".*")\}\s*$',l)
    if m:
        rows.append((m.group(1),m.group(2),None if m.group(3)=='null' else json.loads(m.group(3)),json.loads(m.group(4))))
print(len(rows))
miss=[];nobody=[]
for c,v,u,p in rows:
    if v=='unreadable' or not u: continue
    b=bodies.get(u)
    if not b:
        nobody.append((c,u)); continue
    if not any(norm(p) in norm(x) for x in b):
        miss.append((c,v,u,p))
print("nobody",len(nobody)); 
for x in sorted(set(u for c,u in nobody)): print("  ",x, sum(1 for c,uu in nobody if uu==x))
print("miss",len(miss))
for x in miss: print(x[0],x[1],x[2][-50:],"::",x[3][:120])
cnt=collections.Counter(p for c,v,u,p in rows if v=='ok')
print([ (k[:60],n) for k,n in cnt.items() if n>5])
