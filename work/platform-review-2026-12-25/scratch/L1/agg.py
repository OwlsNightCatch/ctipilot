import json,glob,re,collections
P={"opus":(5,8,.2,20),"sonnet":(2.5,4,.1,10)}
def role(a):
    n=a['name'].lower(); 
    if n=='main': return 'main'
    if 'verify' in n or n.startswith('v') or 'iter' in n: return 'verify'
    if n.startswith('truth') or re.match(r't[a-z]$',n): return 'truth'
    if re.match(r's\d',n) or n.startswith('dr') or n.startswith('g') : return 'research'
    return 'other:'+n
tot=collections.Counter()
for f in sorted(glob.glob('work/*/usage.json')):
    d=json.load(open(f)); 
    r=collections.Counter(); n=collections.Counter(); c=collections.Counter(); comp=collections.Counter()
    for a in d['agents']:
        m=a.get('model') or ''
        p=P['opus' if 'opus' in m else 'sonnet']
        k=role(a); r[k]+=a['cost_usd_est'] or 0; n[k]+=1
        w1=a.get('cache_write_1h',0); w=a['cache_write']
        # check rate
        c['write']+=((w-w1)*p[0]+w1*p[1])/1e6; c['read']+=a['cache_read']*p[2]/1e6
        c['out']+=(a['output']-a.get('thinking',0))*p[3]/1e6; c['think']+=a.get('thinking',0)*p[3]/1e6
    t=d['totals']
    print(d['run_id'][:16],t['cost_usd_est'],'| '+' '.join(f'{k}:{v:.1f}({n[k]})' for k,v in r.items()),'|',' '.join(f'{k}:{v:.1f}' for k,v in c.items()), set(a.get('model') for a in d['agents']))
