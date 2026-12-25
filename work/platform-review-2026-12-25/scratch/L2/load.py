import sys,yaml,json,re,collections
from pathlib import Path
sys.path.insert(0,'tools')
import claim_ledger as cl
L=getattr(yaml,'CSafeLoader',yaml.SafeLoader)
W=Path('work')
def y(p):
    try: return yaml.load(p.read_text(),Loader=L)
    except Exception as e: return None
def fires(since): return sorted(p.name for p in W.glob('2026-*-intel') if p.name[:10]>=since and list(p.glob('scope.iter1*')))
def scope(rid,n):
    out={}
    for p in sorted((W/rid).glob(f'scope.iter{n}*.yaml')):
        d=y(p) or {}
        for c in d.get('claims') or []: out[str(c['claim_id'])]=c
    return out
def verd(rid,n):
    out={}
    for p in sorted((W/rid).glob(f'verification.iter{n}*.claims.yaml')):
        d=y(p) or {}
        for c in (d.get('claims') or []): out[str(c.get('claim_id'))]=c
    return out
def rem(rid,n):
    r={}; p=W/rid/f'remediation.iter{n}.txt'
    if p.is_file():
        for l in p.read_text().splitlines():
            q=[x.strip() for x in l.split('|',3)]
            if len(q)>=3 and q[0].isdigit(): r[int(q[0])]=(q[1],q[2],q[3] if len(q)>3 else '')
    return r
def finds(rid,n):
    f=cl.prior_findings(W/rid,n); r=rem(rid,n)
    for x in f:
        x['adv']=cl._advisory_finding(x)
        x['rem']=r.get(x['_n']); x['cids']=re.findall(r'\b[0-9a-f]{10}\b',str(x.get('claim_id') or x.get('claim_ids') or ''))
        x['klass']=(x.get('class') or (x['rem'][1] if x['rem'] else None) or '-')
    return f
def role(rid,n):
    p=W/rid/f'iter{n}.record.json'
    return json.load(open(p)).get('role') if p.is_file() else None
TRUTH={"F1","F2","F3","F4","F13","F14","F15"}
