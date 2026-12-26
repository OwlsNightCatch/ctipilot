import re,json,glob,statistics as st,os
from datetime import datetime,timedelta,timezone
os.chdir('/home/user/ctipilot')
P=lambda s: (lambda d: d if d.tzinfo else d.replace(tzinfo=timezone.utc))(datetime.fromisoformat(s.replace('Z','+00:00')))
# (window, item, first public signal UTC, basis, entry discovered_at, class)
A=[
('W1','Exchange OWA CVE-2026-145693','2026-12-07T09:06Z','csh','2026-12-07T04:14Z'),
('W1','TeamViewer CVE-2026-125690','2026-12-07T09:57Z','cve','2026-12-10T04:51Z'),
('W1','NemesIIS CVE-2026-142748','2026-12-08T17:59Z','cve','2026-12-10T04:42Z'),
('W1','HTTP.sys CVE-2026-145705','2026-12-08T17:52Z','cve','2026-12-10T04:42Z'),
('W1','IIS CVE-2026-105519','2026-12-10T19:17Z','cve','2026-12-11T04:31Z'),
('W1','Cisco SEG CVE-2026-131530','2026-12-09T16:00Z','vendor','2026-12-10T04:45Z'),
('W1','F5 APM CVE-2026-145717','2026-12-09T15:39Z','cve','2026-12-10T04:45Z'),
('W1','FortiManager CVE-2026-147577','2026-12-09T21:57Z','cve','2026-12-10T04:46Z'),
('W1','FortiWeb CVE-2026-142383','2026-12-09T21:58Z','cve','2026-12-11T05:21Z'),
('W1','PAN-OS CVE-2026-0342','2026-12-09T22:39Z','cve','2026-12-10T04:46Z'),
('W1','NetScaler CTX697390','2026-12-10T14:00Z','cve','2026-12-12T04:24Z'),
('W1','Ivanti ITSM CVE-2026-126124','2026-12-08T15:26Z','cve','2026-12-13T15:36Z'),
('W2','Cisco ASA CVE-2026-131524','2026-12-16T16:00Z','vendor','2026-12-17T04:25Z'),
('W2','Barracuda ESG CVE-2026-151754','2026-12-16T19:30Z','cve','2026-12-17T04:27Z'),
('W2','SonicWall SMA1000 CVE-2026-152654','2026-12-17T19:25Z','cve','2026-12-18T04:31Z'),
('W2','ServiceNow CVE-2026-138442','2026-12-17T19:46Z','cve','2026-12-20T15:53Z'),
('W2','PingAM CVE-2026-133146','2026-12-17T16:05Z','cve','2026-12-18T04:31Z'),
('W2','Keycloak CVE-2026-127227','2026-12-15T16:01Z','cve','2026-12-19T04:45Z'),
('W2','Samba CVE-2026-125632/135113','2026-12-17T12:00Z','vendor day','2026-12-20T04:23Z'),
]
if __name__=='__main__':
    def nxt(t,hours,m=55):
        d=t.replace(minute=0,second=0,microsecond=0)-timedelta(hours=1)
        while True:
            c=d.replace(minute=m)
            if c.hour in hours and c>t: return c
            d+=timedelta(hours=1)
    obs=[]
    for w,n,s,b,e in A:
        s,e=P(s),P(e); l=(e-s).total_seconds()/3600; f=nxt(s,[3]); 
        row=dict(n=n,l=l,d1=(f-s).total_seconds()/3600+.7,d2=(nxt(s,[3,15])-s).total_seconds()/3600+.7,d4=(nxt(s,[3,9,15,21])-s).total_seconds()/3600+.7)
        obs.append(row); print(w,n,b,'obs %.1f'%l,'next daily slot %.1f'%row['d1'],'2/day %.1f'%row['d2'],'4/day %.1f'%row['d4'])
    for k in('l','d1','d2','d4'): 
        v=[max(0,o[k]) for o in obs if o['l']>0]; print(k,len(v),'median %.1f mean %.1f max %.1f'%(st.median(v),st.mean(v),max(v)))
