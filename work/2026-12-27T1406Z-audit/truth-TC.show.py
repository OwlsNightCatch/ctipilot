import re,sys,yaml
txt=open('truth-TC.ledger.yaml').read().split('\npages:')[0]
ent=None; blocks={}
for part in re.split(r'(?m)^  # entry: ',txt)[1:]:
    head,_,rest=part.partition('\n')
    blocks[head.split()[0]]=yaml.safe_load(rest) or []
want=sys.argv[1]
done=set(re.findall(r'claim_id: "?([0-9a-f]{10})',open('truth-TC.claims.yaml').read()))
for e,rows in blocks.items():
    if want in e:
        print('==',e,len(rows))
        for r in rows:
            if r['claim_id'] in done: continue
            t=r.get('text','')
            n=int(sys.argv[2]) if len(sys.argv)>2 else 260
            print(r['claim_id'],'|',r.get('surface'),'|',r.get('why',''),'|',(r.get('urls') or [''])[0][:70],'|',t[:n].replace('\n',' '))
