"""L9 replay: hypothetical scope rules over the 15 intel fires 2026-12-11..25. Read-only."""
import yaml,glob,re,json,collections,sys
R='/home/user/ctipilot/'
items=json.load(open('items.json')); claims=json.load(open('claims.json'))
# id: (kind, terms)   ILLUSTRATIVE VALUES ONLY
RULES={
 # set A: threat classes / content, no estate disclosure
 'A1-card-skimming':('threat',['skimmer','card-skimm','card skimm','skimming','checkout pages','payment pages']),
 'A2-consumer-mobile-malware':('threat',['ghostbroker','fake investment site','android malware','google messages','paragon spyware']),
 'A3-retail-customer-data':('threat',['digitec','ikea','aleno','yotpo']),
 'A4-vendor-statistics':('threat',['annual report','threat insights report','state of ransomware','end-of-year analysis','mobile report']),
 # set B: technology not in use (a hypothetical Microsoft and VMware centred office estate)
 'B1-cms-plugins':('product',['wordpress','joomla','movable type','powercms','popup maker','yootheme','regular labs','meta box','polylang']),
 'B2-kvm-xen-hosts':('product',['proxmox','qemu','xen orchestra','libvncserver','spiceterm']),
 'B3-media-lowcode':('product',['filemaker','catdv']),
 'B4-hosting-panels':('product',['webmin','usermin','cpanel','plesk']),
 'B5-healthcare-integration':('product',['mirth','bridgelink','open integration engine']),
 'B6-refrigeration-hvac':('product',['danfoss','carel']),
 # set C: stress test, perimeter/identity vendors declared absent
 'C1-perimeter-other':('product',['fortinet','fortiweb','fortimanager','fortianalyzer','barracuda email','sonicwall','draytek','seppmail']),
 'C2-identity-other':('product',['pingam','ping identity','evidian','ibm verify','ibm security verify','keycloak','red hat single sign-on']),
}
def hit(terms,s): 
    s=(s or '').lower(); return any(re.search(r'(?<![a-z0-9])'+re.escape(t),s) for t in terms)
def match(rule,title,products):
    kind,terms=RULES[rule]
    if kind=='threat': return 'full' if hit(terms,title) else None
    ps=[p for p in products if isinstance(p,str)]
    n=sum(hit(terms,p) for p in ps)
    if ps and n==len(ps): return 'full'
    if n or hit(terms,title): return 'partial'
    return None
# entries
E={}
for f in glob.glob(R+'entries/**/*.md',recursive=True):
    t=open(f).read()
    if not t.startswith('---\n'): continue
    try: fm=yaml.safe_load(t.split('---\n',2)[1])
    except Exception as e: continue
    E[f[len(R)+8:-3]]=(fm,t)
def exploited(fm):
    st=[s for c in (fm.get('cves') or []) for s in (c.get('status') or [])]
    return any(s in('exploited','cisa-kev') for s in st) or 'actively-exploited' in (fm.get('tags') or []) or fm.get('kind') in('threat','incident')
out=collections.OrderedDict()
used=collections.defaultdict(set); newin={}
for r,c in claims.items():
    for e,n in c.items():
        if e in E: used[e].add(r)
print('== ITEMS (435)')
totI=collections.Counter()
for rule in RULES:
    F=[i for i in items if match(rule,i['title'],i['products'])=='full']; P=[i for i in items if match(rule,i['title'],i['products'])=='partial']
    totI[rule[0]]+=len(F)
    print(rule,'full',len(F),'borderline',sum(i['borderline'] for i in F),'partial',len(P))
    if '-v' in sys.argv:
        for i in F: print('    F',i['rid'][5:10],i['id'],'B' if i['borderline'] else '-',i['novelty'][:3],i['title'][:100])
        for i in P: print('    P',i['rid'][5:10],i['id'],'B' if i['borderline'] else '-',i['novelty'][:3],i['title'][:70],'|',str(i['products'])[:120])
print('items by set',dict(totI))
print('== ENTRIES touched in window:',len(used),'verifier claim checks on entries',sum(n for c in claims.values() for e,n in c.items() if e in E))
for rule in RULES:
    for e in sorted(used):
        fm,_=E[e]; m=match(rule,fm.get('title','')+' '+str(fm.get('headline','')),fm.get('affected_products') or [])
        if m:
            n=sum(claims[r].get(e,0) for r in claims); new=str(fm['run_id'])>='2026-12-11'
            f1=claims.get(str(fm['run_id']),{}).get(e,0)
            print(rule,m,'NEW' if new else 'upd',fm['kind'][:5],fm['priority'],'EXPL' if exploited(fm) else 'none','fires',len(used[e]),'checks',n,e[:70],str(fm.get('affected_products'))[:90] if m=='partial' else '')
