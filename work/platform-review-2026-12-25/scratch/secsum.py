import sys,statistics as st
from pathlib import Path
sys.path.insert(0,'tools');sys.path.insert(0,'site')
import entry_record as er, content_model as cm
L=[];O=[]
k=0
for e in cm.collect_entries(Path('entries'),Path('.').resolve()):
    _,ss=cm.split_update_sections(e.get('body') or '')
    for r in e.get('updates') or []:
        if r.get('internal') or str(r['at'])<'2026-12-10': continue
        for s in ss:
            if str(s['at'])==str(r['at']):
                d=er.section_summary(s['body']); L.append(len(d.split())); O.append(len(str(r['summary']).split())); k+=1
                if k%14==0: print('-',d,'\n   WAS',' '.join(str(r['summary']).split())[:260])
                if '](' in d or '()' in d or '( ' in d: print('BAD',d)
print(len(L),'median words derived',st.median(L),max(L),min(L),'written',st.median(O))
