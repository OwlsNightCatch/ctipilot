import sys,re,json
from pathlib import Path
sys.path.insert(0,'tools');sys.path.insert(0,'site')
import threat_map as t, content_model as cm, run_record
s=t.Store()
print({k:v for k,v in s.entries[-1].items() if k in('sources','updates')})
norm=lambda x:re.sub(r'[^a-z0-9]+',' ',x.lower()).strip()
def host(u): return re.sub(r'^www\.','',re.sub(r'^https?://','',u).split('/')[0])
def url(u): return re.sub(r'^https?://(www\.)?','',u).split('?')[0].split('#')[0].rstrip('/')
for d in range(20,26):
    run=f'2026-12-{d}T0355Z-intel';p=Path('work')/run
    names=json.loads((p/'probe.json').read_text())['threat_watch']['names']
    sec=(p/'slice.S3.md').read_text().split('## Active-threat press watch',1)[1].split('\n## ')[0]
    items=run_record.load_yaml(p/'findings.S3.yaml')
    its=items.get('items') or []
    ents=[e for e in s.entries if e.get('run_id')==run or any(u.get('run_id')==run for u in e.get('updates') or [])]
    print('==',run,len(names),'items',len(its),'entries',len(ents))
    for l in sec.splitlines():
        m=re.match(r'^(\d{4}-\d\d-\d\d \d\d:\d\dZ|\?) \| (.*?) \| (\S+) \| (.*)$',l)
        if not m: continue
        title=m[4];u=re.search(r' → (https?://\S+)',title);title=re.split(r' → https?://| \[covered\?| \(re-?dated',title)[0]
        nm=[n for n in names if f' {norm(n)} ' in f' {norm(title)} ']
        def hit(txt,urls):
            a=u and url(u[1]) in [url(x) for x in urls]
            b=any(host(x)==m[3] or host(x).endswith('.'+m[3]) for x in urls)
            c=[n for n in nm if f' {norm(n)} ' in f' {norm(txt)} ']
            return 'URL' if a else 'HOST+NAME' if b and c else ''
        for i,it in enumerate(its,1):
            txt=json.dumps(it,ensure_ascii=False);h=hit(txt,re.findall(r'https?://[^\s"\\)>,\]]+',txt))
            if h: print('  ITEM',i,h,m[3],title[:70],'=>',it.get('title','')[:80],'|',str(it.get('discovery_trace'))[:110])
        for e in ents:
            h=hit(json.dumps(e.get('title','')+' '.join(map(str,e.get('entities',[])))+str(e.get('_body',e.get('body','')))),[x.get('url','') for x in e.get('sources') or []])
            if h: print('  ENTRY',h,m[3],m[1],title[:70],'=>',e['id'],[ (x.get('url'),x.get('date')) for x in e['sources'] if m[3] in x.get('url','')])
