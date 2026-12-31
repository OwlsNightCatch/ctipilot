import re,sys,os
L=open('truth-TB.ledger.yaml').read()
i=L.index('\npages:')
pages=L[i+8:].split('\n')
M={}
for ln in pages:
    m=re.match(r'\s+"([^"]+)": \{(.*)\}',ln)
    if not m: continue
    url,body=m.group(1),m.group(2)
    f=re.search(r'fetch: (\w+)',body).group(1)
    b=re.search(r'body: ([^,}]+)',body).group(1)
    M[url]=(f,b)
U={}
for ln in open('truth-TB.show5.txt'):
    mm=re.match(r'^(U\d+) (\S+)',ln)
    if mm: U[mm.group(1)]=mm.group(2)
for k in sorted(U,key=lambda x:int(x[1:])):
    u=U[k]; f,b=M.get(u,('?','?'))
    p=os.path.join('..','..',b) if b!='null' else None
    sz=os.path.getsize(p) if p and os.path.exists(p) else 0
    print(k,f,b.split('/')[-1],sz,u[:110])
