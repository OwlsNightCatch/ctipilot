import re,glob,json,collections
L=[]
for f in sorted(glob.glob('runs/2026-12-*/*intel.md')):
    for m in re.finditer(r'borderline-drop:\s*(.+)',open(f).read()):
        L.append((f[16:33],m.group(1).strip()))
cv=re.compile(r'CVE-\d{4}-\d{4,}')
def head(t): return re.split(r' — | – ',t)[0]
W=[x for x in L if cv.search(head(x[1]))]; ANY=[x for x in L if cv.search(x[1])]
print('lines',len(L),'CVE in subject',len(W),'CVE anywhere',len(ANY),'no CVE',len(L)-len(ANY))
print('with Reopen',sum('eopen' in x[1] for x in L))
ids=sorted({c for x in W for c in cv.findall(head(x[1]))}); print('distinct subject CVEs',len(ids))
json.dump({'L':L,'ids':ids},open('/tmp/ac-C/drops.json','w'))
cat=collections.Counter()
P={'covered/no new fact':r'no new|covered|already|no delta|bookkeep|unchanged|restat|adds? (only|no)|same facts|duplicate|existing entr',
'no nexus':r'nexus|no swiss|no european|out of region|foreign|no public.sector|no constituency',
'no exploitation/PoC':r'no exploit|not exploited|no proof|not in KEV|no KEV|none exploited|no PoC|exploitation or',
'patch cycle':r'patch.cycle|regular.cycle|monthly',
'no vector/detail':r'no vector|no technical|unnamed|no detail|not stated|unreadable|no method',
'precondition':r'non.default|needs? an? |authenticated|requires|local |precondition|only where',
'claim/unverified':r'claim|leak.site|unconfirmed|single'}
for r,t in L:
    for k,p in P.items():
        if re.search(p,t,re.I): cat[k]+=1
print(cat)
