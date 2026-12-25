from common_u2 import *
from rewrites import RW
import importlib.util,copy,json
sys.path.insert(0,str(R/'tools'))
import claim_ledger as cl
URL=re.compile(r"\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)")
FACT=re.compile(r"CVE-\d{4}-\d+|\b\d+(?:[.\-:]\d+)+\w*|\b\d[\d,]*\b|`[^`]+`")
out=Path('rewritten');out.mkdir(exist_ok=True)
tot=[0]*8;rows=[]
def page(e):
    b=e['body'];nar,lab,secs,main=parts(e)
    return dict(summary=len(e['summary'].split()),narr=sum(map(rw,nar)),exp=rw(lab.get('Exposure','')),det=rw(lab.get('Detection','')),tri=rw(lab.get('Triage','')),tak=rw(lab.get('Defender takeaway','')),main=rw(main),gate=wc(main),secs=[rw(s['body']) for s in secs],act=[len(a.split()) for a in e.get('actions') or []],note=len((e.get('sourcing_note') or '').split()),ia=len(((e.get('immediate_action')or{}).get('action') or '').split()),rec=[len(u['summary'].split()) for u in e['updates'] if not u.get('internal')],maxs=max(len(y.split()) for p in nar+list(lab.values())+[s['body'] for s in secs] for x in sents(p) for y in re.split(r'[;:] ',x)),cit=len(URL.findall(b)))
def total(p): return p['summary']+p['main']+sum(p['secs'])+sum(p['act'])+p['note']+p['ia']
for i,r in RW.items():
    e=cm.load_entry(R/'entries'/(i+'.md'),R);e['id']=i;old=copy.deepcopy(e);src=e['body'];urls=[s['url'] for s in e['sources']]
    def cite(t):
        def f(m):
            g=[]
            for k in m.group(1).split('+'):
                lbl,frag=r['C'][k];u=[u for u in urls if frag in u]; assert u,(i,k,frag); g.append(f"[{lbl}]({u[0]})")
            return '('+'; '.join(g)+')'
        return re.sub(r"\{([a-z](?:\+[a-z])*)\}",f,t)
    b=[r['narr']]+[f"**{l if l!='Takeaway' else 'Defender takeaway'}:** {r[l]}" for l in('Exposure','Detection','Triage','Takeaway') if l in r]
    ups=[u for u in e['updates'] if not u.get('internal')]
    assert len(ups)==len(r['secs']),i
    for u,s in zip(ups,r['secs']): b.append(f"## Update — {u['at']}\n\n{s}"); u['summary']=sents(plain(cite(s)))[0]
    e['body']=cite('\n\n'.join(b))+'\n'; e['summary']=r['summary'];e['actions']=r['actions'];e['sourcing_note']=r['note']
    if 'ia' in r: e['immediate_action']['action']=r['ia']
    po,pn=page(old),page(e)
    co,cn=[x for x in cl.entry_claims(old)],[x for x in cl.entry_claims(e)]
    alltxt=json.dumps(old,default=str,ensure_ascii=False)
    new=set(FACT.findall(plain(e['body'])+' '+e['summary']+' '+' '.join(e['actions'])+' '+r.get('ia','')+r['note']))
    intro=[f for f in new if f.strip('`') not in alltxt]
    print('\n',i,old['priority'],old['kind']);print('  old',total(po),len(co),'claims',po);print('  new',total(pn),len(cn),'claims',pn);print('  tokens not in the original:',intro)
    kept=json.dumps({k:e[k] for k in('title','headline','cves')},default=str,ensure_ascii=False)+e['summary']+e['body']+' '.join(e['actions'])+r.get('ia','')+r['note']
    dropped=sorted({f for f in FACT.findall(plain(src)) if f.strip('`') not in kept});print('  dropped tokens:',dropped)
    rows.append((i,old['priority'],old['kind'],total(po),total(pn),po['main'],pn['main'],sum(po['secs']),sum(pn['secs']),len(co),len(cn),po['cit'],pn['cit'],po['maxs'],pn['maxs']))
    f=out/(i.replace('/','_')+'.md')
    f.write_text(f"title: {e['title']}\nheadline: {e['headline']}\nsummary: {e['summary']}\n"+(f"immediate_action: {e['immediate_action']['action']}\n" if 'ia' in r else '')+''.join(f"action: {a}\n" for a in e['actions'])+f"sourcing_note: {e['sourcing_note']}\n\n{e['body']}")
print()
for r in rows: print('|'.join(map(str,r)))
s=[sum(r[k] for r in rows) for k in range(3,13)];print(s,'words',round(1-s[1]/s[0],2),'claims',round(1-s[7]/s[6],2))
print('median total',st.median(r[3] for r in rows),st.median(r[4] for r in rows))
