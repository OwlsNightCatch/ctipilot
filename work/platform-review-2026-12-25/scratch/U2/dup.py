from common_u2 import *
import collections
STOP=set("the a an and or of to in on for with by from as at is are was were be been has have had that this it its which who than then not no any all can may could would into over after before since until their they them his her while when where whose also only more most other such one two says said say reports reported according via per each every both out up about under between through during own same new now".split())
def toks(t): return [w for w in re.findall(r"[a-z0-9][a-z0-9.\-_/]*[a-z0-9]|[a-z0-9]",plain(t).lower()) if w not in STOP and len(w)>2]
def stem(w): return re.sub(r"(ing|ed|es|s)$","",w) if not re.search(r"\d",w) else w
def S(t): return {stem(w) for w in toks(t)}
FACT=re.compile(r"CVE-\d{4}-\d+|\b\d+(?:\.\d+)+\w*|\b\d{4}-\d\d-\d\d\b|\b\d[\d,]*\b|`[^`]+`")
def cov(a,b): A=S(a);B=S(b); return len(A&B)/len(A) if A else None
for since in('2026-10-01','2026-12-12'):
    E=load(since);r=collections.defaultdict(list);fact=[]; words_red=[]
    for e in E:
        nar,lab,secs,main=parts(e);N=' '.join(nar);sm=e.get('summary') or ''
        r['summary in narrative'].append(cov(sm,N)); 
        r['summary in main'].append(cov(sm,main))
        r['headline in summary'].append(cov(e.get('headline')or'',sm))
        r['headline in title+summary'].append(cov(e.get('headline')or'',(e.get('title') or'')+' '+sm))
        for l,t in lab.items():
            r[l+' in narr+other labels'].append(cov(t,N+' '+' '.join(v for k,v in lab.items() if k!=l)))
        if e.get('actions'):
            a=' '.join(map(str,e['actions'])); r['actions in main'].append(cov(a,main)); r['takeaway in actions'].append(cov(lab.get('Defender takeaway',''),a))
        for i,s in enumerate(secs):
            r['section in current main+summary'].append(cov(s['body'],main+' '+sm))
            u=[u for u in e['updates'] if str(u.get('at'))==str(s['at'])]
            if u: r['record summary in section'].append(cov(u[0].get('summary')or'',s['body']))
        # summary sentences: near complete repeats (>=75% of content tokens in narrative)
        for s in sents(sm):
            r['~summary sentence >=75% in main'].append((cov(s,main)or 0)>=.75)
        for l,t in lab.items():
            for s in sents(t): r['~label sentence >=60% in narrative'].append((cov(s,N)or 0)>=.6)
        for s in secs:
            for x in sents(s['body']): r['~section sentence >=60% in main'].append((cov(x,main)or 0)>=.6)
        # how many surfaces state each fact token
        surf=[e.get('title')or'',e.get('headline')or'',sm,N]+list(lab.values())+[' '.join(map(str,e.get('actions')or[]))]+[s['body'] for s in secs]+[u.get('summary') or '' for u in e.get('updates')or[] if not u.get('internal')]
        cn=collections.Counter()
        for t in surf:
            for f in set(FACT.findall(plain(t))): cn[f]+=1
        fact+= [v for v in cn.values()]
    print(since)
    for k,v in r.items():
        v=[x for x in v if x is not None]
        print('  ',k,len(v),round(st.mean(v),2) if k[0]=='~' else f"median {st.median(v):.2f} p90 {q(v,.9):.2f}")
    c=collections.Counter(min(x,5) for x in fact);print('   fact stated on n surfaces',{k:round(v/len(fact),2) for k,v in sorted(c.items())},'mean',round(st.mean(fact),2))
