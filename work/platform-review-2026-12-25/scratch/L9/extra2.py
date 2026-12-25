import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('replay2.py').read())
RULES['B1x']=('product',['wordpress','joomla','movable type'])
for e in new:
    m=match('B1x',E[e][0]['title']+' '+str(E[e][0].get('headline')),E[e][0].get('affected_products') or [])
    if m: print('B1 short terms',m,e)
pat=r'deployment|exposure shown|public-sector use|no constituency exposure|running it|the constituency runs|no known Swiss|no Swiss customer|no Swiss exposure|administration using'
L=[d for d in D if re.search(pat,d)]
print('drop lines that turn on unknown exposure',len(L),'of',len(D))
for d in L: print('  ',d[:170])
