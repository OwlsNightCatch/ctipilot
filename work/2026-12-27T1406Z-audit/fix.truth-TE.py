import re,yaml,json
new={
"116e7ad5d2":"Vom neueren Update iOS 26.7.5 gibt es hingegen",
"61e859d7a7":"F5 BIG-IP Incorrect Use of Privileged APIs Vulnerability",
"bba8c1c18e":"2.3-50ubuntu1.1",
"33948dbb2e":"Fixes a Unicode case-handling mismatch in the password reset feature",
}
lines=open('truth-TE.claims.yaml').read().split('\n')
n=0
for i,l in enumerate(lines):
    m=re.match(r'\s*- \{claim_id: "([0-9a-f]+)", verdict: (\w+), source_url: (.*?), passage: (.*)\}$',l)
    if m and m.group(1) in new:
        lines[i]='  - {claim_id: %s, verdict: %s, source_url: %s, passage: %s}'%(json.dumps(m.group(1)),m.group(2),m.group(3),json.dumps(new[m.group(1)][:200],ensure_ascii=False)); n+=1
open('truth-TE.claims.yaml','w').write('\n'.join(lines))
print(n,'rows rewritten')
assert len(yaml.safe_load(open('truth-TE.claims.yaml'))['claims'])==567
