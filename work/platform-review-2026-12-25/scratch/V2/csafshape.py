"""What a CSAF document states: version, category, branch categories, helpers, statuses, remediations, metrics."""
import json,sys,collections as C
for f in sys.argv[1:]:
    d=json.load(open(f)); br=C.Counter(); h=C.Counter(); names=[]
    def w(b):
        for x in b:
            br[x['category']]+=1
            if 'product' in x:
                for k in x['product'].get('product_identification_helper',{}): h[k]+=1
                names.append((x['category'],x['name'],x['product']['product_id']))
            w(x.get('branches',[]))
    t=d.get('product_tree',{}); w(t.get('branches',[]))
    ids=C.Counter(n[2] for n in names)
    print('==',f.split('/')[-1],d['document']['csaf_version'],d['document']['category'],'|',d['document']['title'][:80]); print(' branches',dict(br),'helpers',dict(h),'relationships',len(t.get('relationships',[])),'duplicate ids',sum(v>1 for v in ids.values()))
    print(' sample',names[:2],names[-2:])
    for v in d.get('vulnerabilities',[])[:1]:
        ps=v.get('product_status',{}); print(' ',v.get('cve'),{k:len(x) for k,x in ps.items()},'rem',C.Counter(r['category'] for r in v.get('remediations',[])),'threats',[(x['category'],x['details'][:120]) if 'details' in x else x['category'] for x in v.get('threats',[])][:4],'flags',[x.get('label') for x in v.get('flags',[])][:3], [k for k in v])
        S={k:set(x) for k,x in ps.items()}; a=S.get('known_affected',set())|S.get('first_affected',set())|S.get('last_affected',set()); print('  affected and fixed at once:',len(a&(S.get('fixed',set())|S.get('first_fixed',set())|S.get('known_not_affected',set()))))
