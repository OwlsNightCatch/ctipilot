"""Red Hat rows a second time, with the vendor's own statement and the date through which errata are installed.
usage: rhel.py <rows.json> <dir of hydra cve json> -> rewrites the rows in place"""
import json, sys, re, collections as C
P, D = sys.argv[1:3]; THROUGH = '2026-12-10'
L = lambda x: [x] if isinstance(x, dict) else (x or [])
def answer(d, prod, rel):
    st = [s for s in L(d.get('package_state')) if s['product_name'] == prod]
    re_ = [s for s in L(d.get('affected_release')) if re.match(rel, s['product_name'])]
    open_ = [s for s in st if s['fix_state'] in ('Affected', 'Fix deferred', 'Will not fix', 'Out of support scope')]
    if any(s['fix_state'] == 'Under investigation' for s in st): return 'cannot tell', 'vendor-investigates', '', None
    if open_: return 'affected', 'no-fix-if-installed', ', '.join(sorted({s['package_name'] for s in open_}))[:80], None
    if re_:
        last = max(s['release_date'][:10] for s in re_); pk = ', '.join(sorted({re.sub(r'-\d+:.*', '', s.get('package', '?')) for s in re_}))[:80]
        return ('not affected', 'errata-installed', f'{pk}: last erratum {last}', last) if last <= THROUGH else ('affected', 'erratum-after-patch-date', f'{pk}: {last}', re_[0]['advisory'])
    if st and all(s['fix_state'] == 'Not affected' for s in st): return 'not affected', 'vendor-says-so', '', None
    return 'cannot tell', 'no-statement', '', None
def doc(c):
    d = json.load(open(f'{D}/{c}.json')); return json.loads(d) if isinstance(d, str) else d   # one of 343 answers came encoded twice
rows = json.load(open(P)); c = C.Counter(); flip = []
for r in rows:
    if r['prod'] != 'RHEL 9 servers': continue
    a = answer(doc(r['cve']), 'Red Hat Enterprise Linux 9', r'Red Hat Enterprise Linux 9$')
    if r['ans'] == 'not affected' and a[0] != 'not affected': flip.append((r['cve'], r['det'], a))
    r['ans'], r['why'], r['det'], r['fix'] = a; c[a[:2]] += 1
json.dump(rows, open(P, 'w')); print(c.most_common()); print('CVE record said not affected, Red Hat API disagrees:', flip)
