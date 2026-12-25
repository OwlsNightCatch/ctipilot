"""Evaluate every version named in a CNA record under the CVE algorithm and under the KB enrichment ranges."""
import json,glob,sys,re,collections as C
def key(v):
    # numeric segments first, letters after them: 10.2.9-h1 -> (10,2,9,'h',1). Good enough for a comparison.
    return [(0,int(p)) if p.isdigit() else (1,p) for p in re.findall(r'\d+|[A-Za-z]+',v)]
def cmp(a,b):
    a,b=key(a),key(b)
    for x,y in zip(a,b):
        if x!=y:
            return -1 if x<y else 1
    return (len(a)>len(b))-(len(a)<len(b))
def cna(aff,v):
    """docs/versions.md of the CVE schema: single versions, ranges with changes, else defaultStatus."""
    for e in aff.get('versions',[]):
        if 'lessThan' not in e and 'lessThanOrEqual' not in e and e['version']==v: return e['status']
    for e in aff.get('versions',[]):
        hi=e.get('lessThan') or e.get('lessThanOrEqual')
        if not hi: continue
        inside=(e['version'] in('0','*','') or cmp(e['version'],v)<=0) and (hi=='*' or cmp(v,hi)<(0 if 'lessThan' in e else 1))
        if inside:
            s=e['status']
            for ch in sorted(e.get('changes',[]),key=lambda c:key(c['at'])):
                if cmp(ch['at'],v)<=0: s=ch['status']
            return s
    return aff.get('defaultStatus','unknown')
def enr(item,v):
    for g in item.get('configurations') or []:
        r=(g.get('versions') or {}).get('value')
        if not r: continue
        m=re.match(r'^([\[(])(.*),(.*)([\])])$',r)
        if not m:
            if r==v: return g['status']
            continue
        lo,hi=m[2],m[3]
        if not(lo in('0','*','') or cmp(lo,v)<=(0 if m[1]=='[' else -1)): continue
        if not(hi=='*' or cmp(v,hi)<=(0 if m[4]==']' else -1)): continue
        return g['status']
    return 'nostatement'
T=C.Counter(); per=C.defaultdict(set); ex=C.defaultdict(list); usable=set(); weird=C.Counter()
for f in sorted(glob.glob(sys.argv[1]+'/*.kb.json')):
    t=open(f).read()
    if t.startswith('ERR'): continue
    b=json.loads(t); c=b['cve']; e=b.get('enrichment') or {}
    try: r=json.load(open(f.replace('.kb.','.cl.')))
    except Exception: continue
    for x in r['containers']['cna'].get('affected',[]):
        it=[i for i in e.get('affected') or [] if (i.get('original') or {}).get('product')==x.get('product') and (i.get('original') or {}).get('source')=='cna']
        if len(it)!=1: weird['items '+str(min(len(it),2))]+=1; continue
        vs=set()
        for q in x.get('versions',[]):
            for y in [q.get('version'),q.get('lessThan'),q.get('lessThanOrEqual')]+[z['at'] for z in q.get('changes',[])]:
                if y and re.match(r'^\d[\w.\-]*$',y) and y!='0': vs.add(y)
        for v in vs:
            p,q=cna(x,v),enr(it[0],v); q2='unaffected' if q=='nostatement' and p=='unaffected' else q
            T[(p,q)]+=1
            if p=='unaffected' and q=='affected': per['fixed_called_affected'].add(c); ex['fixed_called_affected'].append((c,x['product'],v))
            if p=='affected' and q!='affected': per['affected_missed'].add(c); ex['affected_missed'].append((c,x['product'],v,q))
        if vs: usable.add(c)
print('CVEs compared',len(usable),weird); print(T); print({k:len(v) for k,v in per.items()})
for k in ex:
    seen=set(); print(k)
    for z in ex[k]:
        if z[0] not in seen and len(seen)<14: seen.add(z[0]); print('  ',z)
