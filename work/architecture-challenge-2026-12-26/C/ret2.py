exec(open('/tmp/ac-C/ret.py').read().split("print(len(r)")[0])
E={e['_f']:e for e in ents}
seen=set()
for i,d,es in sorted(A,key=lambda z:z[1]):
    f=es[0][1]
    if f in seen: continue
    seen.add(f); e=E[f]; last=max(ev['at'] for x in r if x['id']==i for ev in x['events'] if ev['at']<es[0][0])
    print(f"\n## {f[8:]} {e['priority']} ev={e['event_date']} drop1={d[:10]} lastdrop={last[:10]} disc={es[0][0][:10]}")
    print('  src:',[(s['publisher'][:22],str(s['date'])[5:]) for s in e['sources']][:9])
    print('  cves:',[(c['id'][4:],c.get('status'),c.get('cvss')) for c in e['cves']][:4])
    print('  sum:',str(e['summary']).strip()[:330])
print(len(seen))
import subprocess
print('=====INITIAL')
for i,d,es in sorted(A,key=lambda z:z[1]):
    f=es[0][1]
    if f not in seen: continue
    seen.discard(f)
    c=subprocess.run(['git','log','--diff-filter=A','--format=%h %ad','--date=iso','--',f],capture_output=True,text=True).stdout.split('\n')[0]
    if not c: print(f,'nohist'); continue
    t=subprocess.run(['git','show',c.split()[0]+':'+f],capture_output=True,text=True).stdout
    e=yaml.safe_load(t.split('\n---',1)[0][3:])
    print(f[8:60],c[:18],e['priority'],[(s['publisher'][:16],str(s['date'])[5:]) for s in e['sources']],[(x['id'][4:],x.get('status')) for x in e['cves']][:2])
