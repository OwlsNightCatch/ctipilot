import sys,glob,re,yaml,json
sys.path[:0]=['tools','site']
import check_run as cr, content_model as cm
from pathlib import Path
n=0
for d in sorted(glob.glob('work/2026-12-*-intel')):
    rid=Path(d).name
    if rid[:10]<'2026-12-11': continue
    rp=Path(f'runs/{rid[:10]}/{rid}.md')
    if not rp.exists(): continue
    rows=[]
    for p in sorted(glob.glob(d+'/findings.[SG]*.yaml')):
        try: doc=yaml.safe_load(open(p)) or {}
        except Exception as e: print('ERR',p); continue
        items=[i for i in doc.get('items') or [] if isinstance(i,dict)]
        for i in items:
            for r in i.get('cve_table') or []:
                if isinstance(r,dict): rows.append((r,i))
        for r in doc.get('cve_table') or []:
            if isinstance(r,dict): rows.append((r,next((i for i in items if str(r.get('cve')) in str(i.get('cves'))),{})))
    lines=[m.group(1) for m in cr._DROP_LINE_RE.finditer(cm.split_frontmatter(rp.read_text())[1])]
    n+=len(lines); print('##',rid,len(lines),'drops')
    for l in lines:
        subj=l.partition(' — ')[0]
        for r,i in rows:
            c=str(r.get('cve')).upper(); m=re.search(r"\b(10|\d)\.\d\b",str(r.get('cvss') or ''))
            if not m or float(m.group(0))<9: continue
            w=cr._title_tokens(subj); t=cr._title_tokens(str(i.get('title')))
            if c in l.upper() or (len(w&t)>=3 and len(w&t)>=.6*len(w)):
                print(' *',l[:330]); print('     ',c,r.get('cvss'),'| vec',str(r.get('vector'))[:70],'| type',str(r.get('type'))[:110],'| unauth',bool(re.search(r'unauth|pre-?auth|without (?:any )?(?:auth|log|cred)',json.dumps([r,i],default=str),re.I)), 'keys',sorted(r)[:14] if n<20 else ''); break
print(n)
