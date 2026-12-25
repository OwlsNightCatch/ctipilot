import datetime as dt
R=[l.rstrip('\n').split('\t') for l in open('runs.tsv')]
p=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00'))
D=[p(r[7]) for r in R if r[1].startswith('Deploy')]
for r in sorted(R,key=lambda r:r[7]):
    if r[1].startswith('Auto') and r[3]=='success':
        end=p(r[8]); c=[t for t in D if (t-end).total_seconds()>-10]
        g=(min(c)-end).total_seconds() if c else None
        if g is None or g>300: print(r[7],r[5],r[6],'deploy gap s',g)
