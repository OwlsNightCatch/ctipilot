from common_u2 import *
import random
random.seed(1225)
pool=[]
for e in load('2026-10-01'):
    nar,_,_,_=parts(e)
    for p in nar:
        for s in sents(p): pool.append((e['priority'][0]+e['kind'][0],e['id'][11:38],s))
for i,(a,b,s) in enumerate(random.sample(pool,120),1):
    w=s.split(); print(f"{i} {a} {b} [{len(w)}w] {' '.join(w[:48])}{' …' if len(w)>48 else ''}")
