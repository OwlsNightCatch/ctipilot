import re,yaml,glob,difflib,statistics as st
from collections import Counter
R='/home/user/ctipilot/entries/'
E=[]
for f in sorted(glob.glob(R+'2026-1*/*.md')):
    d=f.split('entries/')[1][:10]
    if d<'2026-11-27': continue
    t=open(f).read(); _,fm,b=re.split(r'^---\s*$',t,maxsplit=2,flags=re.M); y=yaml.safe_load(fm)
    main=re.split(r'^## (?:Update|Correction|Improvement) — ',b,flags=re.M)[0]
    pl=lambda s: re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',re.sub(r'\(\[[^\]]*\]\([^)]*\)(?:[;,] *\[[^\]]*\]\([^)]*\))*\)','',s))
    lab={}
    for m in re.finditer(r'^\*\*(Exposure|Detection|Triage|Defender takeaway):\*\*(.*?)(?=^\*\*(?:Exposure|Detection|Triage|Defender takeaway):\*\*|\Z)',main,flags=re.M|re.S): lab[m[1]]=pl(m[2]).strip()
    narr=pl(re.split(r'^\*\*(?:Exposure|Detection|Triage|Defender takeaway):\*\*',main,flags=re.M)[0])
    E.append(dict(id=f.split('entries/')[1][:-3],y=y,narr=narr,lab=lab,main=pl(main),sec=pl(b[len(main):])))
w=lambda s: len(s.split())
if __name__=='__main__':
    print(len(E),Counter(e['y']['priority'] for e in E),Counter(e['y']['kind'] for e in E))
    for p in ['critical','high','notable','routine']:
        S=[e for e in E if e['y']['priority']==p]
        f=lambda g:(round(st.median(map(g,S))),max(map(g,S)))
        print(p,len(S),'summary',f(lambda e:w(e['y']['summary'])),'narr',f(lambda e:w(e['narr'])),'main',f(lambda e:w(e['main'])),'sections',f(lambda e:w(e['sec'])),
          'IA',f(lambda e:w((e['y'].get('immediate_action')or{}).get('action',''))),
          'act/entry',round(sum(len(e['y'].get('actions')or[]) for e in S)/len(S),2),
          {k:sum(k in e['lab'] for e in S) for k in ['Exposure','Detection','Triage','Defender takeaway']},
          {k:round(st.median([w(e['lab'][k]) for e in S if k in e['lab']] or [0])) for k in ['Exposure','Detection','Triage','Defender takeaway']})
    A=[w(a) for e in E for a in e['y'].get('actions')or[]]; print('action words med/max',st.median(A),max(A),'>60:',sum(a>60 for a in A),'of',len(A))
    # sentence counts of labels
    sc=lambda s:len(re.findall(r'[.!?](?:\s|$)',s))
    for k in ['Exposure','Detection','Triage','Defender takeaway']:
        L=[w(e['lab'][k]) for e in E if k in e['lab']]; print(k,'n',len(L),'>120w',sum(x>120 for x in L),'max',max(L))
    # containment: share of 4-word shingles
    def sh(s,n=4):
        t=re.findall(r'[a-z0-9.\-]+',s.lower()); return {tuple(t[i:i+n]) for i in range(len(t)-n+1)}
    def cont(a,b): A=sh(a);return len(A&sh(b))/max(1,len(A))
    print('IA vs actions containment (4-gram)')
    for e in E:
        ia=e['y'].get('immediate_action')
        if ia: print('  ',e['id'][:60],'IAwords',w(ia['action']),round(cont(' '.join(e['y'].get('actions')or[]),ia['action']),2))
    neg=[(e['id'],e['y']['priority'],e['lab']['Detection'][:150]) for e in E if re.match(r"(?i)(no |the (sources?|advisory|vendor|cited)\b[^.;,]*\b(no|not|nothing|none)\b|none |neither|nothing)",e['lab'].get('Detection',''))]
    print('neg detection openers',len(neg),'of',sum('Detection' in e['lab'] for e in E)); [print('  ',*n) for n in neg]
