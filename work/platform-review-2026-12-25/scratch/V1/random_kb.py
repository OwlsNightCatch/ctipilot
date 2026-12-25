"""Random 500 of the 2026 folder at the pinned commit."""
import subprocess,random,json,os,concurrent.futures as cf,collections as C
SHA='aba9c5d7ec783909f1ba0d2c31e9e9b0efce0a28'
n=[l.split('\t')[1] for l in subprocess.run(['git','-C','/tmp/v1/kb','ls-tree','HEAD','2026/'],capture_output=True,text=True).stdout.splitlines()]
random.seed(7);s=random.sample(n,500)
def g(p):
    o='/tmp/v1/rnd/'+p.split('/')[-1]
    if not os.path.exists(o): subprocess.run(['curl','-sS','-m','40','-o',o,f'https://raw.githubusercontent.com/opencve/opencve-kb/{SHA}/{p}'])
    return o
with cf.ThreadPoolExecutor(8) as ex: fs=list(ex.map(g,s))
R=[json.load(open(f)) for f in fs];c=C.Counter();sz=[os.path.getsize(f) for f in fs]
ids=[int(p.split('-')[-1][:-5]) for p in n];print('files',len(n),'max id',max(ids))
for r in R:
    if 'opencve' not in r: c['no opencve key: '+','.join(sorted(r))]+=1;continue
    o=r['opencve'];c['full']+=1
    c['REJECT/desc']+= 'rejected' in (o['description']['data'] or '').lower()[:60]
    for k in('cpes','vendors'): c[k]+=bool(o[k]['data'])
    c['vendors only by enrichment']+=o['vendors']['providers']==['enrichment']
    c['enrichment']+=bool(r.get('enrichment',{}).get('affected'))
    c['enr version']+=any(x.get('versions') for a in r.get('enrichment',{}).get('affected') or [] for x in a.get('configurations') or [])
    c['cvss any']+=any(o['metrics'].get(m,{}).get('data') for m in('cvssV3_1','cvssV3_0','cvssV4_0'))
    c['ssvc']+=bool(o['metrics']['ssvc']['data']);c['nvd key']+='nvd' in r;c['redhat key']+='redhat' in r
    c['created month '+(o['created']['data'] or '?')[:7]]+=1
for k,v in sorted(c.items()):print(v,k)
sz.sort();print('bytes median',sz[250],'mean',sum(sz)/500,'p90',sz[450])
