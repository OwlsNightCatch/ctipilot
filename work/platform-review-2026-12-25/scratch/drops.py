import sys,glob,re
from pathlib import Path
sys.path.insert(0,'site');sys.path.insert(0,'tools')
import check_run as cr, content_model as cm
import collections
tot=0
for d in sorted(glob.glob('work/2026-12-*-intel')):
    rid=Path(d).name
    bad=0
    for p in glob.glob(d+'/findings.[SG]*.yaml'):
        try: cm.parse_yaml_subset(open(p).read())
        except Exception as e: bad+=1
    s=cr._never_scoped_out(rid,cr.ROOT); rp=Path(f'runs/{rid[:10]}/{rid}.md')
    if not rp.exists(): continue
    fm,b=cm.split_frontmatter(rp.read_text())
    lines=[m.group(1) for m in cr._DROP_LINE_RE.finditer(b)]
    maps=[l for l in lines if cr._MAP_REASON_RE.search(l.partition(' — ')[2] or l)]
    # if every drop carried scope:<id>: how many would hit the exploited check
    cr.WARNS.clear(); body='\n'.join('borderline-drop: '+l.replace(' — ',' — scope:x, ',1) for l in lines)
    o=cr.warn; cap=[]; cr.warn=lambda c,m: cap.append(m); orig=cr._active_scope_rules; cr._active_scope_rules=lambda:{'x'}
    cr.ok_=cr.ok; ook=cr.ok; cr.ok=lambda *a:None
    cr.check_drop_reasons({'prompt_version':'4.157','body':body},rid,cr.ROOT); cr.warn=o; cr._active_scope_rules=orig; cr.ok=ook
    tot+=len(lines); print(rid[:10],'unparsed',bad,'severe',len(s),'drops',len(lines),'map',len(maps),'would-flag',[c[:150] for c in cap])
print(tot)
