import json,yaml,glob,re,collections
from pathlib import Path
W=Path('work')
tot=collections.defaultdict(lambda: collections.Counter())
print("fire|new/upd|iters: role verdict T/E/adv claims shards tokK | cost total/ver/share")
for p in sorted(Path('runs').glob('2026-*/*-intel.md')):
    rid=p.stem
    if rid[:10]<'2026-11-27': continue
    fm=yaml.safe_load(p.read_text().split('\n---',1)[0].lstrip('-\n'))
    v=fm.get('verification') or {}
    its=v.get('iterations') or []
    s=[]
    for i in its:
        n=i.get('n'); r=i.get('role') or '?'
        T,E,A=i.get('truth',i.get('truth_count')),i.get('editorial',i.get('editorial_count')),i.get('advisory',i.get('advisory_count'))
        s.append(f"{n}:{r[:5]} {str(i.get('verdict'))[:5]} {T}/{E}/{A} c{i.get('claims_in_scope')} s{i.get('shards')} {round((i.get('subagent_tokens') or 0)/1000)}K")
        k=tot[r]; k['passes']+=1; k['T']+=T or 0; k['E']+=E or 0; k['claims']+=i.get('claims_in_scope') or 0; k[str(i.get('verdict'))]+=1
    uf=W/rid/'usage.json'; c=''
    if uf.is_file():
        u=json.load(open(uf)); ver=sum(a.get('cost_usd_est') or 0 for a in u['agents'] if 'verif' in str(a.get('type')) or 'verif' in a['name'])
        t=u['totals']['cost_usd_est']; c=f"${t} ver ${ver:.2f} {100*ver/t:.0f}%"
    print(rid[:16],fm.get('prompt_version'),f"{fm.get('entries_published')}/{fm.get('entries_updated')}",'|',' ; '.join(s),'|',c)
for r,k in tot.items(): print(r,dict(k))
