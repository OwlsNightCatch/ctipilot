import sys,glob,re
sys.path[:0]=['tools','site']
import check_run as cr, content_model as cm
from pathlib import Path
ents=list(cm.collect_entries(cr.ROOT/'entries',cr.ROOT)); since=sys.argv[1]; n=g=k=0
for d in sorted(glob.glob('work/2026-1*-intel')):
    rid=Path(d).name
    rp=Path(f'runs/{rid[:10]}/{rid}.md')
    if rid[:10]<since or not rp.exists(): continue
    body=cm.split_frontmatter(rp.read_text())[1]; ls=re.findall(r"\bborderline-drop:\s*(.+)",body); n+=len(ls)
    g+=sum(bool(cr._GENERIC_DROP_RE.search(re.split('reopen',l,flags=re.I)[0])) for l in ls)
    for l in ls:
        for m in cr._generic_critical_drops([l],rid,cr.ROOT):
            k+=1; ids=set(re.findall(r'CVE-\d{4}-\d+',m+l))
            later=sorted((str(e.get('discovered_at'))[:10],e.get('priority'),e['id'][:60]) for e in ents if ids&{str(c.get('id') or c.get('cve')) for c in e.get('cves') or []})
            print(rid[:10],'|',l[:230],'\n      ->',m.split('own files ')[1].split(': name')[0],'| entry:',later[:2])
print('lines',n,'generic phrase',g,'flagged',k)
