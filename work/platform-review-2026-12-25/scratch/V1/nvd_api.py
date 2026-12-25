import subprocess,json,time,collections as C
def q(a,b,s=0,n=1):
    u=f'https://services.nvd.nist.gov/rest/json/cves/2.0?pubStartDate={a}T00:00:00.000Z&pubEndDate={b}T23:59:59.999Z&resultsPerPage={n}&startIndex={s}'
    for k in range(4):
        r=subprocess.run(['curl','-sS','-m','90',u],capture_output=True,text=True).stdout
        time.sleep(7)
        try: return json.loads(r)
        except Exception: time.sleep(20)
for a,b in [('2026-07-01','2026-07-31'),('2026-08-01','2026-08-31'),('2026-09-01','2026-09-30'),('2026-10-01','2026-10-31'),('2026-11-01','2026-11-30'),('2026-12-01','2026-12-24')]:
    d=q(a,b); print(a[:7],d and d['totalResults'],flush=True)
for a in ['2026-10-13','2026-11-24','2026-12-10']:
    tot=C.Counter();s=0;conf=0;n=0;dates=C.Counter()
    while True:
        d=q(a,a,s,2000)
        if not d: print('fail');break
        for v in d['vulnerabilities']:
            c=v['cve'];tot[c['vulnStatus']]+=1;n+=1;conf+=bool(c.get('configurations'))
        s+=2000
        if s>=d['totalResults']:break
    print(a,n,dict(tot),'with CPE config',conf,flush=True)
