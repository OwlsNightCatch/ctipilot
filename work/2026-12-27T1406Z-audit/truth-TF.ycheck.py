import yaml,glob,re,html
files={}
for f in glob.glob('quote-bodies/*')+glob.glob('truth-TF.fresh/*')+['truth-TF.acn.txt']:
    try: files[f]=open(f,errors='ignore').read()
    except: pass
bydoc={}
for f,t in files.items():
    m=re.match(r'<!-- (\S+) -->',t)
    if m: bydoc.setdefault(m.group(1),[]).append(f)
def has(p):
    hits=[f for f,t in files.items() if p in t]
    return hits
d=yaml.safe_load(open('truth-TF.yaml'))['entries']
for r in d:
    ps=[('entry',r['passage'])]+[('lead',l['passage']) for l in r.get('leads_6a',[])]
    for k,p in ps:
        h=has(p)
        if not h: print('NOMATCH',r['entry'][:40],k,p[:100])
    u=r['ground_truth_url']
    if u not in bydoc: print('URL not a cached doc',r['entry'][:40],u)
    else:
        if not any(r['passage'] in files[f] for f in bydoc[u]): print('PASSAGE not in URL doc',r['entry'][:40],u)
