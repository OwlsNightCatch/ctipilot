import json,re,glob,html,yaml
S="/home/user/ctipilot/work/2026-12-27T1406Z-audit"
bodies=[]
for f in glob.glob(S+"/quote-bodies/*"):
    raw=open(f,errors="replace").read()
    m=re.match(r'<!-- (\S+) -->',raw)
    if not m: continue
    txt=raw
    if f.endswith('.pdf.txt'):
        try: txt=json.loads(raw[raw.index('{'):])['text']
        except Exception: pass
    bodies.append((m.group(1),txt,f))
d=yaml.safe_load(open(S+"/truth-TD.yaml"))
def chk(tag,p,url=None):
    if not p: return
    exact=[u for u,t,f in bodies if p in t]
    if not exact: print("NOT LITERAL",tag,"::",p[:150])
    elif url and url not in exact: print("OTHER URL",tag,url[-60:],"->",exact[0][-60:])
for e in d['entries']:
    chk(e['entry'][:40],e['passage'],e.get('ground_truth_url'))
    for l in e.get('leads_6a',[]): chk(e['entry'][:40]+" lead "+l['finding'][:30],l['passage'])
