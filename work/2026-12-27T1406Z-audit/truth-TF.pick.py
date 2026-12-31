import re,sys,yaml
led=open('truth-TF.ledger.yaml').read()
ent={}
cur=None
for line in led.splitlines():
    m=re.match(r'\s*# entry: (\S+)',line)
    if m: cur=m.group(1);continue
    m=re.search(r'claim_id: "([0-9a-f]{10})"',line)
    if m and cur: ent[m.group(1)]=cur
rows=yaml.safe_load(open('truth-TF.claims.yaml'))['claims']
want=sys.argv[1:]
for r in rows:
    e=ent.get(r['claim_id'],'?')
    if any(w in e for w in want) and r['verdict']=='ok':
        print(e[11:30],r['claim_id'],r['source_url'][:70] if r['source_url'] else None,'::',r['passage'])
