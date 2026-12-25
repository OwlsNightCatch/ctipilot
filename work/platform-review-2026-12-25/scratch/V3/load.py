"""Stream the changed CVE records out of a contentless cvelistV5 clone into compact JSON lines.
usage: load.py <clone> <want.tsv> <out.jsonl>   (want.tsv: oid, path, A|M)"""
import json, subprocess, sys
clone, want, out = sys.argv[1:4]
rows = [l.rstrip('\n').split('\t') for l in open(want)]
p = subprocess.Popen(['git', '-C', clone, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
n = 0
with open(out, 'w') as fh:
    for oid, path, st in rows:
        p.stdin.write((oid + '\n').encode()); p.stdin.flush()
        size = int(p.stdout.readline().split()[2]); r = json.loads(p.stdout.read(size)); p.stdout.read(1)
        m = r['cveMetadata']; c = r['containers']['cna']
        if m.get('state') != 'PUBLISHED': continue
        ssvc = kev = None; mets = list(c.get('metrics') or [])
        for a in r['containers'].get('adp') or []:
            for x in a.get('metrics') or []:
                o = x.get('other') or {}
                if o.get('type') == 'ssvc': ssvc = {k: v for d in o['content'].get('options', []) for k, v in d.items()}
                if o.get('type') == 'kev': kev = o['content'].get('dateAdded')
                if any(k.startswith('cvss') for k in x): mets.append(x)
        cv = [(k, v.get('baseScore'), v.get('vectorString')) for x in mets for k, v in x.items() if k.startswith('cvss')]
        d = next((x['value'] for x in c.get('descriptions') or [] if x.get('lang', '').startswith('en')), '')
        fh.write(json.dumps(dict(id=m['cveId'], pub=m.get('datePublished'), upd=m.get('dateUpdated'), cna=m.get('assignerShortName'), new=st,
            title=c.get('title'), desc=d[:1500], aff=c.get('affected') or [], ssvc=ssvc, kev=kev, cvss=cv,
            sol=[x.get('value', '')[:800] for x in c.get('solutions') or []], wa=[x.get('value', '')[:500] for x in c.get('workarounds') or []],
            refs=[x.get('url') for x in c.get('references') or []][:12])) + '\n'); n += 1
print(n, 'published')
