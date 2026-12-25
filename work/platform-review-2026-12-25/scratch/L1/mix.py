import json,glob,collections
# context mix over all fires since 12-14 by role
for sel,lab in ((lambda n:'intel' in n,'intel'),(lambda n:'audit' in n,'audit')):
  agg={}
  for f in sorted(glob.glob('work/2026-12-*/usage.json')):
    if not sel(f) or f<'work/2026-12-14': continue
    d=json.load(open(f))
    for a in d['agents']:
        n=a['name'].lower(); r='main' if n=='main' else 'verify' if n.startswith('verify') else 'truth' if n.startswith('truth') else 'research'
        x=agg.setdefault(r,[0,0,collections.Counter(),0,0,collections.Counter()]); x[0]+=1; x[1]+=a['cache_read']; x[3]+=a.get('context_mix',{}).get('own_output_token_reads_est',0); x[4]+=a['prefix']*a['calls']
        for k,v in a.get('context_mix',{}).get('results',{}).items():
            t=v if isinstance(v,(int,float)) else v.get('token_reads_est',0); x[2][k]+=t
            x[5][k]+= v.get('calls',v.get('count',0)) if isinstance(v,dict) else 0
  for r,x in agg.items():
    print(lab,r,'agents',x[0],'reads %.1fM'%(x[1]/1e6),'prefix*calls %.1fM'%(x[4]/1e6),'own output %.1fM'%(x[3]/1e6),'results %.1fM'%(sum(x[2].values())/1e6))
    for k,v in x[2].most_common(14): print('    %-45s %6.1fM  %d'%(k[:45],v/1e6,x[5][k]))
