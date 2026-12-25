"""How much of the churn on older records changes an answer. usage: changed.py <recs.jsonl now> <recs0.jsonl then>"""
import json, sys, collections as C, yaml, pathlib
from engine import *
H = pathlib.Path(__file__).parent; est = yaml.safe_load((H/'estate.yaml').read_text())['components']; tab = yaml.safe_load((H/'names.yaml').read_text())
then = {r['id']: r for r in map(json.loads, open(sys.argv[2]))}; c = C.Counter(); ex = C.defaultdict(list)
for l in open(sys.argv[1]):
    n = json.loads(l); o = then.get(n['id'])
    if not o: continue
    f = [k for k in ('aff', 'ssvc', 'kev', 'cvss', 'sol', 'wa', 'title', 'desc') if n[k] != o[k]]; c['records'] += 1; c['only references or dates changed'] += not f
    for k in f: c['field ' + k] += 1
    a = [(evaluate(o, x, tab[x['product']]), evaluate(n, x, tab[x['product']]), x['name']) for x in est]
    ch = [(p[0], q[0], nm) for p, q, nm in a if (p or [0])[0] != (q or [0])[0] and p and q]; gained = [nm for p, q, nm in a if q and not p]
    c['answer changed'] += bool(ch); c['our product added'] += bool(gained)
    c['fixed version changed, answer the same'] += any(p and q and p[0] == q[0] and p[3] != q[3] for p, q, _ in a)
    act = lambda r: (r['ssvc'] or {}).get('Exploitation') == 'active' or r['kev']
    c['became exploited'] += bool(act(n) and not act(o))
    if ch: ex['answer'].append((n['id'], ch))
    if gained: ex['added'].append((n['id'], gained))
    if act(n) and not act(o): ex['exploited'].append(n['id'])
print(dict(c)); [print(k, len(v), v[:12]) for k, v in ex.items()]
