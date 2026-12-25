import glob,re,yaml,collections
R='/home/user/ctipilot/entries/'
C=collections.defaultdict(lambda:[0,0,0,0,0,0])
ex=[]
for f in sorted(glob.glob(R+'2026-*/*.md')):
    t=open(f).read(); _,fm,b=re.split(r'^---\s*$',t,maxsplit=2,flags=re.M); y=yaml.safe_load(fm); m=f.split('entries/')[1][:7]
    main=re.split(r'^## (?:Update|Correction|Improvement) — ',b,flags=re.M)[0]
    c=C[m]; c[0]+=1; c[1]+=bool(re.search(r'^\*\*Triage:\*\*',main,re.M)); c[2]+=bool(re.search(r'^\*\*Detection:\*\*',main,re.M))
    c[3]+=len(y['summary'].split()); c[4]+=len(y.get('actions') or []); c[5]+=len(re.sub(r'\]\([^)]*\)',']',main).split())
for m,c in sorted(C.items()): print(m,'n',c[0],'triage%',round(100*c[1]/c[0]),'det%',round(100*c[2]/c[0]),'summary w',round(c[3]/c[0]),'actions/entry',round(c[4]/c[0],2),'main w',round(c[5]/c[0]))
