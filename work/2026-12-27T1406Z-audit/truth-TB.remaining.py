import re,sys
done=set(re.findall(r'claim_id: "?([0-9a-f]{10})', open('truth-TB.claims.yaml').read()))
lines=open('truth-TB.show5.txt').read().split('\n')
out=[];cur=None
for l in lines:
    m=re.match(r'^!?\s*F?\s*([0-9a-f]{10}) \|',l) or re.match(r'^[!F ]{0,4}([0-9a-f]{10}) \|',l)
    if m:
        cur=m.group(1); out.append((cur,l))
    elif l.startswith('U') and ' ' in l[:5]:
        cur=None; out.append((None,l))
    elif cur and l:
        out[-1]=(cur,out[-1][1]+' '+l)
rem=[l for c,l in out if c and c not in done]
print(len(rem))
start=int(sys.argv[1]); end=int(sys.argv[2])
for l in rem[start:end]: print(l)
