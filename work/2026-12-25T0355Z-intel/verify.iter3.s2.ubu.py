import re,sys
pkg=None
rows=[]
for ln in open(sys.argv[1]):
    if not ln.startswith('|'): continue
    cells=[c.strip() for c in ln.strip().strip('|').split('|')]
    if len(cells)<3:
        if len(cells)==2: cells=['']+cells
        else: continue
    if cells[0] and cells[0].startswith('linux'): pkg=cells[0]
    m=re.match(r'(\d\d\.\d\d)',cells[1])
    if m and pkg: rows.append((pkg,m.group(1),cells[2].replace('\\','')))
for p,r,s in rows:
    if r in ('22.04','20.04','24.04','16.04','18.04') and 'Not in release' not in s and s!='Ignored':
        print(p,r,s[:120],sep=' | ')
