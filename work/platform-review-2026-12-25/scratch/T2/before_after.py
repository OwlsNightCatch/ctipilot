"""Hit rate of the v4.157 top lists and of the new landscape, same targets, same weeks."""
import sys
from datetime import timedelta
from pathlib import Path
R=Path('/home/user/ctipilot'); sys.path[:0]=[str(R/'tools'),str(R/'site'),str(R/'work/platform-review-2026-12-25/scratch/T2/old')]
import threat_model as t, threat_landscape as tm, content_model as cm
import threat_map_model_old as old
old.CLASSES_PATH=tm.CLASSES_PATH; old.PROFILE_PATH=tm.PROFILE_PATH
st=t.Store(); until=tm.as_of_default(st.entries); al=cm.product_alias_index(st.registry); home=st.lens['home_region']; sec=set(st.lens['sectors'])
def keys(e):
    k=tm.keys_of(e,st.registry,al,st.classes,st.techniques); return k|tm.pattern_keys(e,k,home,sec)
K={e['id']:keys(e) for e in st.entries}
def go(weeks):
    from collections import defaultdict
    res=defaultdict(lambda:[0,0,0,0])
    for i in range(weeks,0,-1):
        a,b=until-timedelta(days=7*i),until-timedelta(days=7*(i-1))
        od=old.build(st.entries,st.registry,as_of=a,classes=st.classes,techniques=st.techniques,lens=st.lens)
        ot={k:{r['key'] for r in v[:old.TOP[k]]} for k,v in od['rows'].items()}
        nt=tm.tops(st.build(a))
        fams={'v4.157: vector, class, actor':(ot,('vector','product_class','actor')),'new: exposure, sector technique, incident, actor':(nt,tm.MEASURED),
          'new without incident rows':(nt,('exposure','sector_technique','actor')),'exposure alone':(nt,('exposure',)),'old class alone':(ot,('product_class',)),'actor alone':(nt,('actor',)),'sector technique alone':(nt,('sector_technique',)),'incident alone':(nt,('incident',))}
        for e in st.entries:
            at=cm.parse_ts(e.get('discovered_at'))
            if e.get('kind') in tm.SKIP_KINDS or not at or not a<at<=b: continue
            tg=tm.is_target(e,home)
            for n,(top,kinds) in fams.items():
                h=bool(tm.carried_by(K[e['id']],top,kinds)); r=res[n]; r[0 if tg else 2]+=h; r[1 if tg else 3]+=1
    for n,(a,b,c,d) in res.items(): print(f'{weeks:>2} weeks | {n} | targets {a}/{b} {100*a/b:.0f} % | others {c}/{d} {100*c/d:.0f} %')
go(4); go(16)
