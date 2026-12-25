"""Prototype: a made-up inventory against the CNA records of the sample. Answers affected, not affected, cannot tell, with the reason.
argv[1]: the sample directory. Run with --names-only to drop the versions from the inventory."""
import json,sys,re,collections as C,importlib.util as U,os
names_only='--names-only' in sys.argv; SCHEMES='--schemes' in sys.argv
INV=[('citrix','netscaler adc|adc','14.1-66.59'),('mitel','micollab','10.2.0.24'),('zimbra','zimbra collaboration suite (zcs)|zimbra collaboration suite','10.1.20'),
('fortinet','fortios','7.4.11'),('fortinet','fortiweb','7.6.8'),('f5','big-ip','17.5.1.3'),('cisco','cisco secure firewall adaptive security appliance (asa) software','9.20.4.10'),
('typo3','typo3 cms','13.4.20'),('n-able','n-central','2026.4.1 HF2'),('grafana','grafana oss','12.2.1'),('oracle','oracle weblogic server','14.1.1.0.0'),
('php group','php','8.3.20'),('microsoft','windows server 2022','10.0.20348.4405'),('red hat','red hat enterprise linux 9','9.6'),('geoserver','geoserver','2.27.3'),('servicenow','servicenow ai platform','Zurich Patch 9')]
def norm(prod,v):
    """Vendor schemes, one rule per product, no general fallback. Returns dotted numbers, or None where the rule does not fit."""
    if not SCHEMES or v is None: return v
    p=prod.lower()
    if p in('netscaler adc','adc'): m=re.match(r'^(\d+\.\d+)-(\d+\.\d+)$',v); return m[1]+'.'+m[2] if m else v
    if p=='micollab': m=re.match(r'^[\d.]+(?: HF\d+)? \((\d+(?:\.\d+)+)\)$',v); return m[1] if m else v
    if p=='n-central': m=re.match(r'^(\d+\.\d+\.\d+)(?: HF(\d+))?$',v); return (m[1]+'.0.'+(m[2] or '0')) if m else v
    return v
num=re.compile(r'^\d+(\.\d+)*$'); K=lambda v:[int(x) for x in v.split('.')]
def dotted(v): return bool(num.match(v or ''))
def cmp(a,b):
    a,b=K(a),K(b); n=max(len(a),len(b)); a+= [0]*(n-len(a)); b+=[0]*(n-len(b)); return (a>b)-(a<b)
def status(aff,v):
    """CVE schema docs/versions.md. None with a reason where the comparison is not defined."""
    P=aff.get('product') or ''; vs=[dict(e,**{k:norm(P,e[k]) for k in('version','lessThan','lessThanOrEqual') if k in e}) for e in aff.get('versions') or []]; v=norm(P,v); d=aff.get('defaultStatus','unknown'); undecided=None
    for e in vs:
        if 'lessThan' not in e and 'lessThanOrEqual' not in e and e['version']==v: return e['status'],'version is listed'
    for e in vs:
        hi=e.get('lessThan') or e.get('lessThanOrEqual')
        if not hi:
            if not dotted(e['version']) : undecided='version stated in words: '+e['version'][:40]
            continue
        lo=e['version']; lo='0' if lo in('*','','unspecified','n/a') else lo
        if not dotted(v) or not dotted(lo) or not(hi=='*' or dotted(hi)) or any(not dotted(c['at']) for c in e.get('changes',[])):
            undecided='no order defined for '+(hi if hi!='*' else (e.get('changes') or [{'at':lo}])[0]['at'])[:40]; continue
        if cmp(lo,v)<=0 and (hi=='*' or cmp(v,hi)<(1 if 'lessThanOrEqual' in e else 0)):
            s=e['status']
            for ch in sorted(e.get('changes',[]),key=lambda c:K(c['at'])):
                if cmp(ch['at'],v)<=0: s=ch['status']
            return s,'inside the range from %s to %s'%(lo,hi)
    if undecided: return None,undecided
    if d=='unknown': return None,'version not listed and the vendor states no default'
    return d,'outside every stated range, vendor default is '+d
out=C.Counter(); why=C.Counter(); per=C.defaultdict(C.Counter); cves=set(); hit=set(); ex={}
for c in json.load(open(sys.argv[1]+'/rows.json')):
    try: a=json.load(open(f'{sys.argv[1]}/{c}.cl.json'))['containers']['cna']['affected']
    except Exception: continue
    for vend,prods,ver in INV:
        m=[x for x in a if vend in (x.get('vendor') or '').lower() and (x.get('product') or '').lower() in prods.split('|')]
        if not m: continue
        hit.add(c)
        r=[(None,'inventory names no version')] if names_only else [status(x,ver) for x in m]
        s='affected' if any(x[0]=='affected' for x in r) else 'cannot tell' if any(x[0] in(None,'unknown') for x in r) else 'not affected'
        t=next((x[1] for x in r if (x[0]==s.replace('not affected','unaffected')) or (s=='cannot tell' and x[0] in(None,'unknown'))),'')
        out[s]+=1; per[prods.split('|')[0]][s]+=1
        if s=='cannot tell': why[re.sub(r'(for|words:) .*',r'\1 ...',t)]+=1
        if s=='not affected' and '--list' in sys.argv: print('NOT',c,prods.split('|')[0],ver,[(e['version'],e.get('lessThan') or e.get('lessThanOrEqual')) for x in m for e in x.get('versions',[])][:5])
        ex.setdefault((prods.split('|')[0],s),(c,ver,t))
print(len(hit),'CVEs name an inventory product,',sum(out.values()),'answers',dict(out)); print(why)
for p,v in per.items(): print(f'  {p:60}',dict(v))
for k,v in list(ex.items()): print('  ',k,v)
