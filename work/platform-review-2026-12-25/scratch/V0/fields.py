import sys; sys.path.insert(0,'/home/user/ctipilot/work/platform-review-2026-12-25/scratch/V0')
from load import *; from collections import Counter
E=load()
sel=[e for e in E if str(e['discovered_at'])[:10]>='2026-10-26']
cv=[(e,c) for e in sel for c in e.get('cves') or []]
for k in ('vector','type','auth'): print(k,Counter(str(c.get(k)) for _,c in cv).most_common(12))
print('cvss types',Counter(type(c.get('cvss')).__name__ for _,c in cv))
import random
random.seed(1)
for e,c in random.sample(cv,14): print(e['_id'],c['id'],'| A:',c['affected'],'| F:',c['fixed'])
def f(x): return str(x or '')
pat_ns=re.compile(r'not stated|unknown|not given|none stated|not named|no fix|unspecified|not published',re.I)
A=[f(c['affected']) for _,c in cv];Fx=[f(c['fixed']) for _,c in cv]
print('affected notstated',sum(bool(pat_ns.search(a)) for a in A),'null',sum(not a for a in A),'has digit version',sum(bool(re.search(r'\d+\.\d+|\bKB\d|build',a)) for a in A),'len>80',sum(len(a)>80 for a in A),'; median len',sorted(map(len,A))[len(A)//2])
print('fixed notstated',sum(bool(pat_ns.search(a)) for a in Fx),'null',sum(not a for a in Fx),'has digit',sum(bool(re.search(r'\d+\.\d+|\bKB\d|build',a)) for a in Fx))
mach=re.compile(r'^\s*(?:[<>]=?\s*)?v?\d[\w.\-+]*(\s*(?:to|through|-|–|,|<|before)\s*v?\d[\w.\-+]*)*\s*$')
print('affected parse as bare range',sum(bool(mach.match(a)) for a in A), 'fixed bare',sum(bool(mach.match(a)) for a in Fx),'of',len(A))
print(Counter(a for a in A).most_common(10)); print(Counter(a for a in Fx).most_common(10))
# vendor advisory: first source role primary host
ve=[e for e in sel if e['kind']=='vulnerability']
from urllib.parse import urlparse
print(Counter(urlparse(e['sources'][0]['url']).netloc for e in ve).most_common(40))
print('verif',Counter(e['verification'] for e in ve))
print('cvss vector string in entry',sum('CVSS:3' in e['_raw'] or 'CVSS:4' in e['_raw'] for e in ve))
