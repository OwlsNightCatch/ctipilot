import re, sys, html
t = open(sys.argv[1], encoding='utf-8', errors='replace').read()
rows = re.findall(r'<tr\b.*?</tr>', t, re.S)
def txt(c):
    c = re.sub(r'<[^>]+>', ' ', c)
    return re.sub(r'\s+', ' ', html.unescape(c)).strip()
n = 0
for r in rows:
    cells = [txt(c) for c in re.findall(r'<t[dh]\b.*?</t[dh]>', r, re.S)]
    line = ' | '.join(cells)
    if re.search(sys.argv[2], line):
        n += 1
        print(line[:900]); print('---')
print('matching rows:', n, 'of', len(rows))
