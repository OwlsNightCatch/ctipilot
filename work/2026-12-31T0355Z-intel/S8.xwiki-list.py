import sys,re
h=sys.stdin.read()
rows=re.findall(r'href="(/xwiki/xwiki-platform/security/advisories/GHSA-[a-z0-9-]+)"[^>]*>(.*?)</a>(.*?)(?=href="/xwiki/xwiki-platform/security/advisories/GHSA|\Z)', h, re.S)
for u,t,rest in rows:
    d=re.search(r'datetime="([0-9-]+)T', rest)
    s=re.search(r'>\s*(Critical|High|Moderate|Low)\s*<', rest)
    title=re.sub(r'<[^>]+>','',t).strip()
    if d: print(d.group(1), u.split('/')[-1], s.group(1) if s else '?', title)
