import re,json,sys,subprocess
rid=sys.argv[1]; W=f'work/{rid}/'
cnt=dict((m[0],int(m[1])) for m in re.findall(r'# entry: (\S+) \((\d+) claims\)',open(W+'truth-TZ.ledger.yaml').read()))
allids=[l[8:-3] for l in open('/tmp/all.txt').read().split()]
for i in allids: cnt.setdefault(i,0)
# groups that belong together
G=[['papercut'],['apple'],['f5-big-ip'],['bacs-first','ai-agent-attacks-on-us','artex','leaderboard'],['btee','publica','dbmilch','konfipay','oberent','railaway','vaudoise','abacus','axpo','lausanne'],['wordpress','syncpress','forminator','elementor','one-operator','yootheme','balbooa'],['n-able'],['danfoss','carel'],['cve-2026-142748-nemesiis','drupal'],['ivanti-suspends','servicenow'],['cisco-asa','cisco-secure-fmc']]
units=[];used=set()
for g in G:
    u=[i for i in allids if i not in used and any(k in i for k in g)]
    used|=set(u); units.append(u)
units+= [[i] for i in allids if i not in used]
units.sort(key=lambda u:-sum(cnt[i] for i in u))
bins=[[] for _ in range(6)]
tot=lambda b:sum(cnt[i] for i in b)
for u in units: min(bins,key=tot).extend(u)
plan={}
for n,b in zip('ABCDEF',bins):
    plan['T'+n]=sorted(b); print('T'+n,len(b),tot(b))
q=[l.split('#')[0].strip()[8:-3] for l in subprocess.run(['python3','tools/legacy_review.py','--unaudited','--next','30'],capture_output=True,text=True).stdout.splitlines() if l.startswith('entries/')]
q=[x for x in q if x not in allids] ; print('queue',len(q))
plan['TG']=q[0::2]; plan['TH']=q[1::2]
json.dump({'window':['2026-12-20T14:06:25Z',open(W+'main.started_at').read().strip()],'batches':plan},open(W+'audit-plan.json','w'),indent=1)
