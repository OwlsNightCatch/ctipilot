"""Field fill of the CVE record against the OpenCVE KB for the sampled CVEs."""
import json,sys,os,re,collections as C
d=sys.argv[1]; rows=json.load(open(d+'/rows.json')); n=C.Counter(); ex=C.defaultdict(list); lag=[]
def L(c,k):
    try: return json.load(open(f'{d}/{c}.{k}.json'))
    except Exception: return None
NA=('n/a','unknown','','unspecified',None)
for c,r in rows.items():
    a,b=L(c,'cl'),L(c,'kb')
    n['all']+=1
    if not a: n['no_cve_record']+=1; ex['no_cve_record'].append(c); continue
    n['rec']+=1
    cna=a['containers']['cna']; adps=a['containers'].get('adp',[])
    aff=cna.get('affected',[])
    named=[x for x in aff if x.get('vendor','').lower() not in NA and x.get('product','').lower() not in NA]
    if named: n['cna_vendor_product']+=1
    def rng(v): return v.get('lessThan') or v.get('lessThanOrEqual')
    real=[x for x in named if any(rng(v) or (v.get('version') or '').lower() not in NA+('all','*') for v in x.get('versions',[]))]
    if real: n['cna_version']+=1
    good=[x for x in real if any(rng(v) and re.match(r'^[\d][\w.\-+]*$',str(rng(v))) for v in x.get('versions',[]))]
    if good: n['cna_range_evaluable']+=1
    else:
        ex['not_evaluable'].append((c,[(x.get('vendor'),x.get('product'),[ (v.get('version'),rng(v)) for v in x.get('versions',[])][:2]) for x in aff][:1]))
    if any('packageURL' in x or 'packageName' in x for x in aff): n['purl_or_pkg']+=1
    if any('packageURL' in x for x in aff): n['purl']+=1
    if any(x.get('cpes') for x in aff) or cna.get('cpeApplicability'): n['cna_cpe']+=1
    if any(v.get('versionType') in('semver',) for x in aff for v in x.get('versions',[])): n['semver']+=1
    if any(v.get('versionType')=='custom' for x in aff for v in x.get('versions',[])): n['custom']+=1
    if any(x.get('defaultStatus')=='unaffected' for x in aff): n['default_unaffected']+=1
    if any(x.get('defaultStatus') in(None,'unknown') for x in aff): n['default_absent_unknown']+=1
    if cna.get('solutions'): n['solutions']+=1
    if cna.get('workarounds'): n['workarounds']+=1
    if cna.get('exploits'): n['exploits']+=1
    if cna.get('metrics'): n['cna_cvss']+=1
    v=[x for x in adps if 'Vulnrichment' in x.get('title','')]
    ss=[m['other'] for x in v for m in x.get('metrics',[]) if 'other' in m]
    if any(o['type']=='ssvc' for o in ss): n['ssvc']+=1
    if any(o['type']=='kev' for o in ss): n['adp_kev']+=1
    if any(x.get('cpes') for y in v for x in y.get('affected',[])): n['adp_cpe']+=1
    if not b: n['no_kb']+=1; ex['no_kb'].append(c); continue
    n['kb']+=1; o=b['opencve']
    ve=(o.get('vendors') or {}).get('data') or []; cp=(o.get('cpes') or {}).get('data') or []
    if ve: n['kb_vendors']+=1
    if any('$PRODUCT$' in x for x in ve): n['kb_products']+=1
    else: ex['kb_no_product'].append((c,r['prio'],r['ap']))
    if cp: n['kb_cpes']+=1
    nv=b.get('nvd') or {}
    if nv.get('configurations'): n['nvd_config']+=1
    n['nvd_'+str(nv.get('vulnStatus'))]+=1
    if any(m.get('versionEndExcluding') or m.get('versionEndIncluding') for cf in nv.get('configurations') or [] for no in cf.get('nodes',[]) for m in no.get('cpeMatch',[])): n['nvd_range']+=1
    if b.get('redhat'): n['redhat']+=1
    ks=(o.get('metrics') or {}); 
    for k in ks: 
        if (ks[k] or {}).get('data'): n['kbm_'+k]+=1
for k,v in n.most_common(): print(f'{v:5} {k}')
json.dump(ex,open(d+'/ex.json','w'),indent=1)
