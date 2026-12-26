import sys; sys.path.insert(0,'/tmp/ac-B')
import glob,re,json,statistics as st
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta,timezone
from collections import Counter
import ref
P=lambda s:(lambda d:d if d.tzinfo else d.replace(tzinfo=timezone.utc))(datetime.fromisoformat(s.strip("' ").replace('Z','+00:00')))
E=[]
for f in sorted(glob.glob('entries/2026-*/*.md')):
    if f[8:18]<'2026-09-01': continue
    fm=open(f).read().split('\n---',1)[0]
    if not re.search(r'\npriority: (critical|high)',fm) or not re.search(r'\nkind: vulnerability',fm): continue
    c=re.findall(r'- id: "?(CVE-\d+-\d+)',fm)
    if c: E.append((f[8:-3],c[:4],P(re.search(r'\ndiscovered_at: "?([^"\n]+)',fm)[1]),re.search(r'\nevent_date: "?([^"\n]+)',fm)[1],re.search(r'\nrun_id: (\S+)',fm)[1]))
need=[c for e in E for c in e[1] if c not in ref.C]
with ThreadPoolExecutor(8) as x: list(x.map(ref.rec,need))
json.dump(ref.C,open(ref.cache,'w'))
S=[]
for h,cs,d,ev,r in E:
    ts=[P(ref.C[c]) for c in cs if ref.C.get(c) and not ref.C[c].startswith('ERR')]
    if not ts: continue
    t=min(ts)
    if abs((t-P(ev.strip("' ")[:10])).total_seconds())<=48*3600: S.append((h,t,d,r))
print('entries',len(E),'with a CVE record within 48 h of event_date',len(S))
print('record hour UTC',sorted(Counter(s[1].hour for s in S).items()))
lead=[(s[2]-s[1]).total_seconds()/3600 for s in S]
print('entry before record',sum(l<0 for l in lead),'median h',round(st.median(lead),1))
pub=lambda t,H,run=2.2:(lambda c:c+timedelta(hours=run))(min(c for k in range(0,3) for h in H for c in [t.replace(hour=0,minute=0,second=0,microsecond=0)+timedelta(days=k,hours=h)] if c>t))
def work(t,a=6,b=16):  # next Swiss office hour (07-17 CET) weekdays
    while True:
        if t.weekday()<5 and a<=t.hour<b: return t
        t=(t+timedelta(hours=1)).replace(minute=0,second=0)
def m(H,run=2.2):
    g=[(pub(s[1],H,run)-s[1]).total_seconds()/3600 for s in S]; w=[(work(pub(s[1],H,run))-work(s[1])).total_seconds()/3600 for s in S]
    return 'live median %.1f mean %.1f | office wait median %.1f mean %.1f, no wait %d%%'%(st.median(g),st.mean(g),st.median(w),st.mean(w),100*sum(x<=1 for x in w)/len(w))
A=3+55/60
for n,H in(('daily 03:55',[A]),('daily 21:55',[A+18]),('daily 11:55',[A+8]),('03:55+11:55',[A,A+8]),('03:55+15:55',[A,A+12]),('4 a day',[A,A+6,A+12,A+18]),('6 a day',[A+4*i for i in range(6)])): print(n,m(H))
H=[i for i in range(24)]; print('signal start, hourly poll, 1 h fire',m(H,1.0))
