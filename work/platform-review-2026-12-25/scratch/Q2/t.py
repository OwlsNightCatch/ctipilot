import sys,time,collections; sys.path[:0]=['tools','site']; import claim_ledger as cl
t=time.time(); H=cl.readings(); print(len(H),time.time()-t)
slow=0;n=0
for w in (cl.ROOT/'work').iterdir():
    for p in list(w.glob('verification.iter*.claims.yaml'))+list(w.glob('truth-*.claims.yaml')):
        n+=1
        if any(l.strip() and not l.startswith(('claims:','#')) and not cl._ROW_RE.match(l) for l in p.read_text().splitlines()): slow+=1; ex=p
print(n,'files, yaml fallback',slow,ex)
