import json,glob,re,collections,os
for role in ('verify','research','main'):
    C=collections.Counter();N=collections.Counter();n=0;T=collections.Counter()
    for f in sorted(glob.glob('work/2026-12-*-intel/usage.json')):
        if f<'work/2026-12-14': continue
        for a in json.load(open(f))['agents']:
            r='main' if a['name']=='main' else 'verify' if a['name'].startswith('verify') else 'research'
            if r!=role: continue
            n+=1
            for k in ('calls','tool_calls','cache_write','cache_read','output','thinking','prefix','peak'): T[k]+=a[k]
            for k,v in a['context_mix']['results'].items(): C[k]+=v['chars'];N[k]+=v['n']
    print(role,n,{k:round(v/n) for k,v in T.items()},'result chars/agent',round(sum(C.values())/n))
    for k,v in C.most_common(14): print('   %-32s chars/agent %6d  n/agent %.1f'%(k[:32],v/n,N[k]/n))
