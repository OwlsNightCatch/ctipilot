# one reader's label per sampled narrative sentence (sample.py order): anything not listed is K (used by a responder)
import re
A=[4,8,30,34,48,56,60,70,96,109,110,111,115,116]; S=[5,51,57,61,66]; V=[18,49,74,77,79,112]; H=[6,9,35,43,55,63,92,97,105]
R_=[12,32,64]; N=[7,14,27,28,36,46,59,67,85,86,91,101,114]; B=[10,17,23,41,83,84,102]; D=[44,53,69]
L={i:c for c,l in dict(absence=A,score=S,versions=V,chronology=H,relay=R_,victim_scale=N,background=B,narration=D).items() for i in l}
if __name__=='__main__':
    from common_u2 import *
    import random,collections
    random.seed(1225);pool=[]
    for e in load('2026-10-01'):
        for p in parts(e)[0]:
            for s in sents(p): pool.append(s)
    smp=random.sample(pool,120);w=collections.Counter();c=collections.Counter()
    for i,s in enumerate(smp,1): k=L.get(i,'keep');w[k]+=len(s.split());c[k]+=1
    print(c);T=sum(w.values());print({k:round(v/T,2) for k,v in w.items()})
