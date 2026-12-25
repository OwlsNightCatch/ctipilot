import yaml,glob,re,collections
C=collections.Counter
T=collections.defaultdict(C); RR=C(); mod=C()
for d in sorted(glob.glob('work/2026-12-*T*-*')):
    rid=d[5:]
    if not re.match(r'2026-12-\d\dT\d{4}Z-(intel|audit)$',rid): continue
    for f in sorted(glob.glob(d+'/verification.iter*.findings.yaml')):
        it=int(re.search(r'iter(\d+)',f).group(1))
        try: x=yaml.safe_load(open(f))
        except Exception as e: print('ERR',f,str(e)[:60]); continue
        for g in x or []:
            if not isinstance(g,dict): continue
            adv=str(g.get('category','')).endswith('advisory')
            low='low confidence' in str(g.get('summary'))
            k=str(g.get('class'))
            phase='first' if it==1 else 'later'
            T[phase][k]+=1
            e=str(g.get('entry'))
            if 'runs/' in e or 'run-record' in e or e.startswith(rid) or '-intel' in e or '-audit' in e:
                RR[(rid[:10]+rid[-6:],phase,'adv' if adv or low else 'counted')]+=1
            if k=='modality' and it>1: mod[(rid[:10]+rid[-6:],it,'adv' if adv or low else 'counted')]+=1
for p in T: print(p,T[p].most_common(20))
print('run-record findings'); [print(' ',k,v) for k,v in sorted(RR.items())]
print('modality later'); [print(' ',k,v) for k,v in sorted(mod.items())]
