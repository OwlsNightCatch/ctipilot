"""Every Microsoft row of the engine against the fixed builds in Microsoft's own update guide. usage: msrc_check.py <rows.json>"""
import json, sys, subprocess, collections as C, concurrent.futures as F
R = [r for r in json.load(open(sys.argv[1])) if r['prod'] in ('Windows 11 24H2', 'Windows Server 2022', 'Exchange Server SE', 'SharePoint Server SE') and r['why'] != 'bundled-part']
V = {'Windows 11 24H2': ('Windows 11 Version 24H2 for x64-based Systems', '10.0.26100.10248'), 'Windows Server 2022': ('Windows Server 2022', '10.0.20348.5870'),
     'Exchange Server SE': ('Microsoft Exchange Server Subscription Edition RTM', '15.02.2562.058'), 'SharePoint Server SE': ('Microsoft SharePoint Server Subscription Edition', '16.0.20326.20278')}
t = lambda s: tuple(int(x) for x in s.split('.'))
def get(c):
    for _ in range(3):
        p = subprocess.run(['curl', '-sS', '--max-time', '40', '-G', 'https://api.msrc.microsoft.com/sug/v2.0/en-US/affectedProduct', '--data-urlencode', f"$filter=cveNumber eq '{c}'"], capture_output=True, text=True)
        try: return c, json.loads(p.stdout)['value']
        except Exception: pass
    return c, None
with F.ThreadPoolExecutor(8) as x: D = dict(x.map(get, sorted({r['cve'] for r in R})))
c = C.Counter(); bad = []
for r in R:
    name, ours = V[r['prod']]; v = D[r['cve']]
    if v is None: c[r['ans'], 'no answer from the vendor'] += 1; continue
    kb = [k for x in v if x['product'] == name for k in x.get('kbArticles') or []]
    full = [k['fixedBuildNumber'] for k in kb if k.get('fixedBuildNumber') and 'Hotpatch' not in (k.get('downloadName') or '')]
    if not any(x['product'] == name for x in v): truth = 'product not listed'
    elif not full: truth = 'no fixed build stated'
    else: truth = 'not affected' if t(ours) >= max(map(t, full)) else 'affected'
    c[r['ans'], truth] += 1
    if truth != r['ans']: bad.append((r['cve'], r['prod'], r['ans'], truth, full, r['det']))
print(len(D), 'CVEs', dict(c)); print(len(bad), bad[:15])
