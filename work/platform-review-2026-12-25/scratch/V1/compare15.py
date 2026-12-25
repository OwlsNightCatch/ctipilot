import json,yaml,glob
P=['CVE-2026-131530','CVE-2026-147577','CVE-2026-0342','CVE-2026-145717','CVE-2026-142748','CVE-2026-151754','CVE-2026-133146','CVE-2026-152654','CVE-2026-141110','CVE-2026-123903','CVE-2026-127227','CVE-2026-154269','CVE-2026-146670','CVE-2026-133469','CVE-2026-90817']
E=json.load(open('/tmp/v1/entries.json'))
for p in P:
    r=json.load(open(f'/tmp/v1/rec/{p}.json'));o=r['opencve'];n=json.load(open(f'/tmp/v1/nvd/{p}.json'));n=n.get('cve',n);m=json.load(open(f'/tmp/v1/mitre/{p}.json'))['containers']['cna']
    es=[(e,c) for e in E for c in e['cves'] if c['id']==p]; es.sort(key=lambda x:x[0]['disc']);e,c=es[0]
    print('=====',p,e['prio'],e['f']);print('ENTRY disc',e['disc'],'| affected:',c.get('affected'),'| fixed:',c.get('fixed'),'| cvss',c.get('cvss'),'| status',c.get('status'),'| products',e['products'])
    cr=o['changes'][0]['created']
    print('KB created',o['created']['data'][:16],'first change',cr[:16],'changes',[(x['created'][:16],','.join(d['type'] for d in x['data'])) for x in o['changes'][1:7]])
    print('KB vendors',[v for v in o['vendors']['data']][:8],o['vendors']['providers'],'| cpes',len(o['cpes']['data']),o['cpes']['data'][:3])
    print('KB enr',[(a['vendor'],a['product'],(a.get('enrichment')or{}).get('confidence_source'),[(x.get('status'),(x.get('versions')or{}).get('value')) for x in a.get('configurations')or[]][:7]) for a in r['enrichment'].get('affected')or[]][:4])
    print('KB metrics',{k:(v['data'].get('score') if k.startswith(('cvss','epss')) else v['data']) for k,v in o['metrics'].items() if v['data']})
    print('NVD',n.get('vulnStatus'),[ {k:x[k] for k in x if k.startswith('version') or k=='criteria'} for a in n.get('configurations')or[] for b in a['nodes'] for x in b['cpeMatch']][:5])
    print('CNA aff',json.dumps([(a.get('vendor'),a.get('product'),a.get('defaultStatus'),(a.get('versions')or[])[:3]) for a in m.get('affected')or[]])[:900]);print('CNA sol',json.dumps(m.get('solutions'))[:350],'| wa',json.dumps(m.get('workarounds'))[:250],'| expl',json.dumps(m.get('exploits'))[:200])
    print('KB refs',len(o['references']['data']),o['references']['data'][:4]);print('desc',o['description']['data'][:350].replace('\n',' '))
