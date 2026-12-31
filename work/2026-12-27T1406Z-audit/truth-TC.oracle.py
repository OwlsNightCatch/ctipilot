import re, html, collections
t=open('quote-bodies/0c1be46ff408b61a.html.txt',errors='replace').read()
rows=[]
for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', t, re.S):
    cells=[html.unescape(re.sub(r'<[^>]+>','',c)).strip() for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', tr, re.S)]
    if cells and re.match(r'CVE-\d{4}-\d+$', cells[0]):
        rows.append(cells)
print('rows',len(rows),'lengths',collections.Counter(len(r) for r in rows))
def sel(r):
    try: score=float(r[5])
    except: return False
    return score>=9.0 and r[4].strip().lower()=='yes'
s=[r for r in rows if sel(r)]
print('selected rows',len(s),'unique cves',len(set(r[0] for r in s)))
for r in s:
    print(r[0],r[1][:45],'|',r[2][:40],'|',r[3],'|',r[5],r[6],r[7],r[10],'|',r[-2][:80] if len(r)>=16 else r)
others=[r for r in rows if r[4].strip().lower()!='yes' and r[5].replace('.','').isdigit() and float(r[5])>=9.0]
print('>=9 not-unauth rows',len(others),[(r[0],r[5],r[4]) for r in others][:12])
