import datetime as dt
R=[l.rstrip('\n').split('\t') for l in open('runs.tsv')]
p=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00'))
D=sorted([r for r in R if r[1].startswith('Deploy')],key=lambda r:r[7])
skip=[r for r in D if r[3]=='skipped']
canc=[r for r in D if r[3]=='cancelled']
ok=[r for r in D if r[3]=='success']
def nextok(t): 
    c=[r for r in ok if p(r[8])>t]; return min(c,key=lambda r:r[8]) if c else None
killed=[]
for s in skip:
    hit=[c for c in canc if p(c[7])<=p(s[7]) and -5<=(p(c[8])-p(s[7])).total_seconds()<=90]
    if hit:
        for c in hit:
            n=nextok(p(c[8])); killed.append(c)
            print('KILLED',c[7],'by skip',s[7],'next ok after',round((p(n[8])-p(c[7])).total_seconds()/60,1) if n else None,'min', c[2])
    else: print('skip no victim',s[7])
print('skipped',len(skip),'cancelled',len(canc),'killed-by-skip',len(killed))
# superseded cancels: max gap to next success
g=[(round((p(nextok(p(c[8]))[8])-p(c[7])).total_seconds()/60,1),c[7]) for c in canc if c not in killed and nextok(p(c[8]))]
print('superseded',len(g),'worst',sorted(g)[-4:])
d=sorted((p(r[8])-p(r[7])).total_seconds() for r in ok); print('deploy s median',d[len(d)//2],'p90',d[int(len(d)*.9)],'max',d[-1])
m=sorted((p(r[8])-p(r[7])).total_seconds() for r in R if r[1].startswith('Auto') and r[3]=='success'); print('merge s median',m[len(m)//2],'p90',m[int(len(m)*.9)],'max',m[-1])
