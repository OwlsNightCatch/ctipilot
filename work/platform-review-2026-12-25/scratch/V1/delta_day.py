"""One day of cvelistV5 changes: which decision fields the raw CVE records carry."""
import json, sys
data = open(sys.argv[1], 'rb').read(); i = 0; recs = []
while i < len(data):
    j = data.index(b'\n', i); size = int(data[i:j].split()[2]); body = data[j+1:j+1+size]; i = j + 2 + size
    r = json.loads(body)
    if isinstance(r, dict) and r.get('cveMetadata', {}).get('state') == 'PUBLISHED': recs.append(r)
n = len(recs); c = {}
def add(k, v): c[k] = c.get(k, 0) + bool(v)
for r in recs:
    a = r['containers']['cna']; aff = a.get('affected') or []
    vs = [v for x in aff for v in x.get('versions') or []]
    adp = [m for p in r['containers'].get('adp', []) for m in p.get('metrics') or []]
    real = [x for x in aff if (x.get('vendor') or 'n/a').lower() not in ('n/a', 'unknown', '')]
    add('vendor named by the CNA', real); add('version entry', vs)
    add('machine range', any(v.get('lessThan') or v.get('lessThanOrEqual') for v in vs))
    add('solutions', a.get('solutions')); add('workarounds', a.get('workarounds'))
    add('CNA CVSS', any(k.startswith('cvss') for m in a.get('metrics') or [] for k in m))
    add('CISA SSVC', any((m.get('other') or {}).get('type') == 'ssvc' for m in adp))
print(n, 'published records'); [print(f'{k}: {v} ({v/n:.0%})') for k, v in c.items()]
