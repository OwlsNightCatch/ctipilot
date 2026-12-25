import re,html,json,sys,collections
sys.path.insert(0,'/home/user/ctipilot/work/platform-review-2026-12-25/scratch/V0')
from load import *
store=collections.defaultdict(list)
for e in load():
    for c in e.get('cves') or []: store[c['id']].append((e['_id'],e['priority'],str(e['discovered_at'])[:10],c))
seen=set(json.load(open(R/'state/cves_seen.json'))['cves'][0].keys()) and {c['id'] for c in json.load(open(R/'state/cves_seen.json'))['cves']}
def rep(name,S,crit=set()):
    a=S&set(store); print(f'{name}: CVEs {len(S)}, in cves[] {len(a)} ({100*len(a)/max(1,len(S)):.1f}%), in cves_seen {len(S&seen)}; critical {len(crit)}, covered {len(crit&set(store))}')
    print('   entries',sorted({x[0] for c in a for x in store[c]})); return a
D='/tmp/v0/idx/'
# --- Fortinet
adv={}
for p in range(1,17):
    t=open(D+f'forti_{p}.html').read(); t=re.sub(r'<[^>]+>','|',t); t=html.unescape(re.sub(r'\s+',' ',t))
    parts=re.split(r'(?=FG-IR-\d\d-\d+ )',t)
    for q in parts[1:]:
        i=q.split(' ')[0]; pub=re.search(r'Published:[| ]+([A-Z][a-z]{2} \d\d, \d{4})',q); sev=re.search(r'\|\| (Critical|High|Medium|Low|Info)\w* \|',q)
        adv[i]=(pub and pub.group(1),sev and sev.group(1),set(re.findall(r'CVE-\d{4}-\d{4,}',q)),re.search(r'^\S+ ([^|]*)',q).group(1))
print('fortinet advisories read',len(adv),collections.Counter((a[0] or '')[:3]+(a[0] or '')[-4:] for a in adv.values()).most_common(6))
nov={k:a for k,a in adv.items() if a[0] and a[0].startswith('Nov') and a[0].endswith('2026')}
S=set().union(*[a[2] for a in nov.values()]); 
rep(f'Fortinet Nov ({len(nov)} advisories, sev {dict(collections.Counter(a[1] for a in nov.values()))})',S,set().union(*[a[2] for a in nov.values() if a[1]=="Critical"]) if nov else set())
for k,a in nov.items(): print('   ',k,a[1],a[0],sorted(a[2]),a[3][:70],'IN' if a[2]&set(store) else '-')
# --- Cisco
x=open(D+'eb6d85',encoding='utf8',errors='ignore').read(); cs=[]
for i in re.findall(r'<item>(.*?)</item>',x,re.S):
    pd=re.search(r'<pubDate>(.*?)</pubDate>',i,re.S).group(1).strip(); ti=html.unescape(re.search(r'<title>(.*?)</title>',i,re.S).group(1)); d=html.unescape(re.search(r'<description>(.*?)</description>',i,re.S).group(1))
    fp=re.search(r'(?:First Published|Published)[^\d]{0,20}(\d{4}[^<]{0,20})',d); sev=re.search(r'Security Impact Rating:\s*(\w+)',d)
    cs.append((pd,ti,sev and sev.group(1),set(re.findall(r'CVE-\d{4}-\d{4,}',i))))
print('cisco pubDates',sorted(c[0][:10] for c in cs)[:3],sorted(c[0][:10] for c in cs)[-2:],collections.Counter(c[0][:7] for c in cs))
nc=[c for c in cs if c[0].startswith('2026-11')]; S=set().union(*[c[3] for c in nc])
rep(f'Cisco Nov RSS ({len(nc)} advisories, sev {dict(collections.Counter(c[2] for c in nc))})',S,set().union(set(),*[c[3] for c in nc if c[2]=='Critical']))
for c in nc: print('   ',c[2],c[0][:10],sorted(c[3])[:6],c[1][:90],'IN' if c[3]&set(store) else '-')
# --- Microsoft
d=json.load(open(D+'msrc.json')); names={}
def walk(o):
    if isinstance(o,dict):
        if 'ProductID' in o and 'Value' in o: names[str(o['ProductID'])]=o['Value']
        for z in o.values(): walk(z)
    elif isinstance(o,list):
        for z in o: walk(z)
walk(d['ProductTree'])
ms=[];mar=0;edge=0
for q in d['Vulnerability']:
    pids={str(p) for s in q.get('ProductStatuses') or [] for p in s.get('ProductID') or []}
    pn={names.get(p,'') for p in pids}
    if pn and all(re.search(r'azl|cbl|mariner|azure linux',n,re.I) for n in pn): mar+=1; continue
    ti=(q.get('Title') or {}).get('Value') or ''
    if pn and all('Edge' in n for n in pn): edge+=1; continue
    rd=min([str(h.get('Date')) for h in q.get('RevisionHistory') or []] or [q.get('ReleaseDate')])
    T=[(t.get('Type'),(t.get('Description') or {}).get('Value') or '') for t in q.get('Threats') or []]
    ex=any('Exploited:Yes' in t[1] for t in T); cr=any(t[0]==3 and 'Critical' in t[1] for t in T); lik=any('Exploitation More Likely' in t[1] for t in T)
    ms.append((q['CVE'],ti,rd[:10],ex,cr,lik,max([float(c.get('BaseScore') or 0) for c in q.get('CVSSScoreSets') or []] or [0]),pn))
print('msrc total',len(d['Vulnerability']),'azure linux only',mar,'edge only',edge,'other',len(ms),collections.Counter(m[2][:7] for m in ms).most_common(4))
N=[m for m in ms if m[2].startswith('2026-11')]
S={m[0] for m in N}; rep('Microsoft Nov',S,{m[0] for m in N if m[4]})
rep('  exploited',{m[0] for m in N if m[3]}); rep('  more likely',{m[0] for m in N if m[5]}); rep('  cvss>=9',{m[0] for m in N if m[6]>=9})
ws=[m for m in N if any('Windows Server 2022' in n for n in m[7])]; rep('  Windows Server 2022',{m[0] for m in ws},{m[0] for m in ws if m[4]})
ex=[m for m in N if any('Exchange' in n for n in m[7])]; rep('  Exchange',{m[0] for m in ex},{m[0] for m in ex if m[4]})
print([ (m[0],m[1][:70],m[6],m[0] in store) for m in N if m[4] and any('Windows Server 2022' in n for n in m[7])])
# --- Red Hat
rh=json.load(open(D+'e42395')); print('redhat rows',len(rh),collections.Counter(r['severity'] for r in rh))
rep('Red Hat Nov',{r['CVE'] for r in rh},{r['CVE'] for r in rh if r['severity']=='critical'}); rep(' important',{r['CVE'] for r in rh if r['severity']=='important'})
print('---- extra'); 
for m in N:
    if any('Exchange' in n for n in m[7]): print('EXCH',m[0],m[1][:80],'crit' if m[4] else '',m[6],'likely' if m[5] else '',m[0] in store)
on=[m for m in N if m[4] and not re.search(r'Azure|Copilot|365|Entra|Dynamics|Power|Online|Fabric|Purview|Cloud',m[1])]
print('critical',sum(m[4] for m in N),'critical and title not cloud',len(on)); 
print('more likely sample',[(m[0],m[1][:60],m[6]) for m in N if m[5]][:12])
print('ms severity products onprem count windows11',len([m for m in N if any('Windows 11' in n for n in m[7])]))
