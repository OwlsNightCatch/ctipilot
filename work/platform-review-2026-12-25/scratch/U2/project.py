from common_u2 import *
import collections
def split2(t): return [y for s in sents(t) for y in re.split(r'[;:] ',s) if y.strip()]
B={'routine':100,'notable':200,'high':250,'critical':250}
def check(e):
    nar,lab,secs,main=parts(e);w={};m=rw(main);b=B[e['priority']]
    w['main']=m/b
    w['summary']=len((e.get('summary')or'').split())/45
    w['label']=max([rw(v) for v in lab.values()]or[0])/80
    w['section']=max([rw(s['body']) for s in secs]or[0])/60
    w['action']=max([len(str(a).split()) for a in e.get('actions')or[]]or[0])/60
    w['note']=len((e.get('sourcing_note')or'').split())/35
    w['sentence']=max([len(y.split()) for p in nar+list(lab.values())+[s['body'] for s in secs] for y in split2(p)]or[0])/40
    w['ia']=len(((e.get('immediate_action')or{}).get('action')or'').split())/45 if isinstance(e.get('immediate_action'),dict) else 0
    return w
if __name__=='__main__':
    for since in('2026-10-01','2026-12-12','2026-12-24'):
        E=load(since);C=collections.Counter();F=collections.Counter()
        for e in E:
            for k,v in check(e).items(): C[k]+=v>1;F[k]+=v>1.5
        L=[len(y.split()) for e in E for p in parts(e)[0]+list(parts(e)[1].values()) for y in split2(p)]
        print(since,len(E),'over bound',dict(C),'over 1.5x',dict(F),'clause-sentence len',mp(L),'share>40',round(sum(x>40 for x in L)/len(L),2))
    A=load('2025-01-01')
    c=collections.Counter()
    for e in A:
        l=parts(e)[1]; c['takeaway']+='Defender takeaway' in l;c['exposure']+='Exposure' in l;c['detection']+='Detection' in l;c['any']+=bool(l); c['none and no actions']+=not l and not e.get('actions'); c['main>200']+=rw(parts(e)[3])>200;c['takeaway or actions']+=bool('Defender takeaway' in l or e.get('actions'))
    print(len(A),c)
    for since in ('2026-12-12','2025-01-01'):
        E=load(since);v0=[];v1=[];n=[]
        for e in E:
            nar,lab,secs,main=parts(e); act=sum(len(str(a).split()) for a in e.get('actions')or[]); s1=sents(e.get('summary')or'')[:1]
            whole=len((e.get('headline')or'').split())+act+rw(main)+sum(rw(s['body']) for s in secs)
            first=len((e.get('headline')or'').split())+(len(s1[0].split()) if s1 else 0)+act+rw(lab.get('Defender takeaway',''))+rw(lab.get('Exposure',''))
            v0.append(whole);v1.append(first);n.append(rw(main)-rw(lab.get('Exposure',''))-rw(lab.get('Defender takeaway','')))
        print(since,'open words now',mp(v0),'first screen (headline, summary sentence 1, actions, takeaway, exposure)',mp(v1))
    # template fragment
    t=(R/'prompts/entry-template.md').read_text();fr=t[t.index('> A supply-chain'):t.index('The example is purely')].replace('> ','').replace('>','')
    print('template fragment words',rw(fr),'first sentence',len(sents(fr)[0].split()),[len(s.split()) for s in sents(fr)])
