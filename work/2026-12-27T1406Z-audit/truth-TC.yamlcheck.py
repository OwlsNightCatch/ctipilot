import yaml,glob,re,unicodedata,html
def norm(s):
    s=unicodedata.normalize('NFKC', html.unescape(s))
    s=s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\xad','')
    s=re.sub(r'\[([^\]]*)\]\((?:[^()]|\([^)]*\))*\)', r'\1', s)
    s=re.sub(r'\\u003c.*?\\u003e',' ',s)
    s=re.sub(r'<[^>]{0,300}>',' ',s)
    s=s.replace('\\n',' ').replace('\\_','_').replace('\\','').replace('**','').replace('`','')
    return re.sub(r'\s+',' ',s).strip()
texts=[norm(open(f,errors='replace').read()) for f in glob.glob('quote-bodies/*.txt')]
d=yaml.safe_load(open('truth-TC.yaml'))
ps=[]
for r in d['entries']:
    if r['passage']: ps.append((r['entry'][:30],'main',r['passage']))
    for x in r.get('findings',[]): ps.append((r['entry'][:30],x['claim_id'],x['passage']))
    for x in r.get('leads_6a',[]): ps.append((r['entry'][:30],'lead',x['passage']))
bad=[(a,b,c[:100]) for a,b,c in ps if not c or not any(norm(c) in t for t in texts)]
print(len(ps),'checked; not found:',bad)
