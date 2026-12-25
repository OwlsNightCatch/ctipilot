import re,glob,collections
import yaml
keys=collections.Counter();ct=collections.Counter()
for p in glob.glob('work/2026-12-2*-intel/findings.S*.yaml'):
    try:d=yaml.load(open(p),Loader=yaml.CSafeLoader)
    except Exception as e: print(p,'bad');continue
    for i in d.get('items') or []: keys.update(list(i))
    for r in d.get('cve_table') or []:
        ct.update([f"{str(r.get('exploited'))[:40]}|{r.get('kev')}"])
print(keys);print(ct.most_common(25))
SUBJ=r"(?:[\w'’.-]+\s+){0,8}?"
NEG=re.compile(r"^(?:(?:so |and )?there (?:is|are) (?:no|nothing)\b|(?:no|nothing|none of|neither)\b|"+SUBJ+r"(?:gives?|names?|states?|publish(?:es)?|carr(?:y|ies)|describes?|lists?|offers?|provides?|contains?|includes?|has|have)\s+(?:no|nothing|neither|none)\b)",re.I)
n=0
for p in sorted(glob.glob('entries/2026-*/*.md')):
    for m in re.finditer(r'^\*\*Detection:\*\*\s*(.*)',open(p).read(),re.M):
        t=re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1",m.group(1)); n+=1
        if NEG.search(t): print('*',p[8:70],'::',t[:150])
print(n)
