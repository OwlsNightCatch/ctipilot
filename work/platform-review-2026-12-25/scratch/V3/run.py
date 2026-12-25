"""Thirty days of real records against the made-up estate. usage: run.py <recs.jsonl> <kev.json> [out.jsonl]"""
import json, sys, re, collections as C, pathlib, yaml
from engine import *
H = pathlib.Path(__file__).parent; ROOT = H.parents[3]
est = yaml.safe_load((H/'estate.yaml').read_text())['components']; tab = yaml.safe_load((H/'names.yaml').read_text())
START = '2026-11-25'
kev = {v['cveID']: v for v in json.load(open(sys.argv[2]))['vulnerabilities']}
ent = C.defaultdict(list); expl = set()
for f in sorted((ROOT/'entries').glob('*/*.md')):
    t = f.read_text(); fm = t.split('\n---\n', 1)[0]
    for m in re.finditer(r'- id: (CVE-\d{4}-\d+)(.*?)(?=\n  - id:|\n[a-z_]+:)', fm, re.S):
        ent[m[1]].append(f.parent.name + '/' + f.stem)
        if re.search(r'status: \[[^\]]*exploited', m[2]): expl.add(m[1])
BOD = {('Y','Y','Y','T'):'3d+f',('Y','Y','Y','P'):'3d',('Y','Y','N','T'):'3d+f',('Y','Y','N','P'):'14d',('Y','N','Y','T'):'3d',('Y','N','Y','P'):'14d',('Y','N','N','T'):'14d',('Y','N','N','P'):'60d',
 ('N','Y','Y','T'):'3d+f',('N','Y','Y','P'):'14d',('N','Y','N','T'):'14d',('N','Y','N','P'):'14d',('N','N','Y','T'):'60d',('N','N','Y','P'):'60d',('N','N','N','T'):'upgrade',('N','N','N','P'):'upgrade'}
def facts(r):
    s = r['ssvc']; src = 'cisa'
    if s: a, t = s.get('Automatable') == 'yes', s.get('Technical Impact') == 'total'
    else:  # not yet assessed: a provisional reading of the vector, marked as such
        v = ' '.join(x[2] or '' for x in r['cvss']); src = 'vector'
        a = bool(re.search(r'AV:N/AC:L/(AT:N/)?PR:N/UI:N', v)); t = bool(re.search(r'C:H/I:H/A:H|VC:H/VI:H/VA:H', v))
    x = r['id'] in kev or (s or {}).get('Exploitation') == 'active' or r['id'] in expl
    return x, a, t, src
rows = []; total = C.Counter(); like = C.Counter()
for l in open(sys.argv[1]):
    r = json.loads(l); new = (r['pub'] or '') >= START
    old = not new and (kev.get(r['id'], {}).get('dateAdded', '') >= START)
    total['new' if new else 'old, newly in KEV' if old else 'old, other change'] += 1
    if not (new or old): continue
    for c in est:
        e = evaluate(r, c, tab[c['product']])
        if not e: continue
        if e[1] == 'name-unconfirmed': like[(c['name'], e[2])] += 1; continue
        x, a, t, src = facts(r); ex = 'Y' if c['exposure'] == 'internet-facing' else 'N'
        rows.append(dict(cve=r['id'], prod=c['name'], ans=e[0], why=e[1], det=e[2], fix=e[3], exp=ex, exploited=x, auto=a, total=t, src=src,
            bod=BOD[ex, 'Y' if x else 'N', 'Y' if a else 'N', 'T' if t else 'P'], entry=ent.get(r['id'], []), day=(kev[r['id']]['dateAdded'] if old else r['pub'])[:10],
            naive=naive(r, c, tab[c['product']]) if c['version'] != 'automatic' else None, cvss=max([x[1] or 0 for x in r['cvss']] or [0]), old=old, title=(r['title'] or r['desc'])[:110]))
json.dump(rows, open(sys.argv[3] if len(sys.argv) > 3 else '/tmp/V3/rows.json', 'w'))
def tabl(R):
    p = C.defaultdict(C.Counter)
    for r in R: p[r['prod']][r['ans']] += 1; p[r['prod']]['why ' + r['why']] += 1
    for k in p: print('  %-28s' % k, dict(p[k]))
if __name__ == '__main__':
    print('records', dict(total)); print('CVEs naming the estate', len({r['cve'] for r in rows}), 'rows', len(rows), C.Counter(r['ans'] for r in rows))
    print('by CVE:', C.Counter(min((r['ans'] for r in rows if r['cve'] == c), key=['affected', 'cannot tell', 'not affected'].index) for c in {r['cve'] for r in rows}))
    print('reasons', C.Counter((r['ans'], r['why']) for r in rows).most_common()); tabl(rows)
    print('look-alikes', like.most_common(40))
