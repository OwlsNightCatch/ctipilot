import json,sys
P=sys.argv[1]
def add(rows):
    with open(P,'a') as fh:
        for cid,v,url,psg in rows:
            assert len(psg)<=200,(cid,len(psg))
            fh.write('- '+json.dumps({"claim_id":cid,"verdict":v,"source_url":url,"passage":psg},ensure_ascii=False)+'\n')
rows=json.load(sys.stdin)
add(rows)
print('added',len(rows))
