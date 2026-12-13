import json,sys
rows=json.load(open(sys.argv[1]))
with open('verification.iter3.s2.claims.yaml','a') as f:
    for cid,verdict,url,passage in rows:
        f.write('- '+json.dumps({"claim_id":cid,"verdict":verdict,"source_url":url,"passage":passage[:200]},ensure_ascii=False)+'\n')
print(len(rows),'rows appended')
