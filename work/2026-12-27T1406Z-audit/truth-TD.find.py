import sys,json,re,glob,html
S="/home/user/ctipilot/work/2026-12-27T1406Z-audit"
url=sys.argv[1]
for f in glob.glob(S+"/quote-bodies/*"):
    raw=open(f,errors="replace").read()
    m=re.match(r'<!-- (\S+) -->',raw)
    if not m or m.group(1)!=url: continue
    txt=raw
    if f.endswith('.pdf.txt'):
        txt=json.loads(raw[raw.index('{'):])['text']
    elif f.endswith('.html.txt'):
        txt=html.unescape(re.sub(r'<[^>]+>',' ',txt))
    t=re.sub(r'\s+',' ',txt)
    for pat in sys.argv[2:]:
        for mm in list(re.finditer(pat,t))[:1]:
            print(f[-28:], "::", t[max(0,mm.start()-60):mm.end()+160])
