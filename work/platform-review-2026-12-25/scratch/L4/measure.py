import re
P='/home/user/ctipilot/prompts/cti-run.md'
L=open(P).read().split('\n')
b=re.split(r'^@@ (\d+)-(\d+)\n',open('/home/user/ctipilot/work/platform-review-2026-12-25/scratch/L4/drafts.txt').read(),flags=re.M)[1:]
T=[0,0]
def part(n): return 1 if n<389 else 2 if n<578 else 3
S={1:0,2:0,3:0}
for i in range(0,len(b),3):
    a,z,t=int(b[i]),int(b[i+1]),b[i+2].strip('\n')
    old=len('\n'.join(L[a-1:z])); new=len(t); T[0]+=old;T[1]+=new; S[part(a)]+=old-new
    print(f'{a}-{z}: {old} -> {new}  saves {old-new} ch  {round((old-new)/2.27)} tok')
print(T,T[0]-T[1],round((T[0]-T[1])/2.27),S)
tot={k:0 for k in S}
for n,l in enumerate(L,1): tot[part(n)]+=len(l)+1
print(tot, sum(tot.values()))
for n in (498,312,714): print(n,len(L[n-1]))
