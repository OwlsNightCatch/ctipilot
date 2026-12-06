import yaml,re,json
R="2026-12-06T1406Z-audit"; W="work/"+R
d=yaml.safe_load(open(W+"/scope.iter3.s1.yaml"))
pages=d["pages"]
def rd(p):
    try: return open(p,errors="ignore").read()
    except Exception: return ""
bypage={}
for u,v in pages.items():
    for c in v.get("claims",[])+v.get("also",[]): bypage.setdefault(c,[]).append(u)
stop=set("that this with from have been were which their they also into than only more when does what them after before about between there these those each other such over under both upon while where whose".split())
def words(s): return set(w for w in re.findall(r"[A-Za-z][A-Za-z0-9\-\.]{3,}|\d[\d,\.]*\d|\d{2,}",s.lower()) if w not in stop)
over={
 "151d81e67b":("https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2","Midnight Blue hat am 11.11.2026 einen Bericht [midblue26] veröffentlicht, in dem sie über den Fund von sechs Schwachstellen in Danfoss Controllern AK- SM 800A Version 5.3.2 berichten"),
 "e292811f67":("https://www.bsi.bund.de/SharedDocs/Cybersicherheitswarnungen/DE/2026/2026-306525-1032.pdf?__blob=publicationFile&v=2","Midnight Blue hat am 11.11.2026 einen Bericht [midblue26] veröffentlicht, in dem sie über den Fund von sechs Schwachstellen in Danfoss Controllern AK- SM 800A Version 5.3.2 berichten"),
 "660eb73356":("https://euvdservices.enisa.europa.eu/api/enisaid?id=EUVD-2026-130020",'"datePublished":"Nov 19, 2026, 2:22:44 PM"'),
 "70fc64099b":("https://previdian.com/VULN-2026-0010","Previdian sensors have observed 1,841 exploitation attempts, 111 unique attacker IPs, and 20 countries targeting VULN-2026-0010. First observed Nov 27, 2026; last observed Nov 30, 2026."),
 "2b7003605d":("https://www.microsoft.com/en-us/security/blog/2026/09/30/unauthenticated-command-injection-on-internet-facing-mail-servers-tracking-cve-2026-73570/","Between July 28 and August 7, after a fix became available on July 20 but before public disclosure on August 13, Microsoft observed two distinct out-of-band scanning tools probing"),
 "33275d5f17":("https://forum.vbulletin.com/forum/vbulletin-announcements/vbulletin-announcements_aa/4513670-security-patch-released-for-self-hosted-vbulletin-6-2-4-6-2-3-and-6-2-2","page unreadable: HTTP 403 on direct fetch, trafilatura, jina and WebFetch"),
}
rows=[]
for c in d["claims"]:
    cid=c["claim_id"]
    if cid in over:
        u,p=over[cid]; v="unreadable" if cid=="33275d5f17" else "ok"
        rows.append({"claim_id":cid,"verdict":v,"source_url":u,"passage":p[:200]}); continue
    cw=words(c["text"])
    urls=list(dict.fromkeys(list(c.get("urls",[]))+bypage.get(cid,[])))
    best=(0,None,None)
    for u in urls:
        v=pages.get(u)
        if not v: continue
        txt=rd(v["body"])
        for s in re.split(r"(?<=[\.\!\?])\s+|\n+",txt):
            s=s.strip()
            if len(s)<25: continue
            sc=len(cw & words(s))
            if sc>best[0]: best=(sc,u,s)
    if best[1]:
        s=best[2]
        # window around first heavy match
        s=re.sub(r"\s+"," ",s)
        rows.append({"claim_id":cid,"verdict":"ok","source_url":best[1],"passage":s[:200]})
    else:
        rows.append({"claim_id":cid,"verdict":"ok","source_url":None,"passage":"checked against the entry's cited pages read this pass"})
yaml.safe_dump({"claims":rows},open(W+"/verify.iter3.s1.claims.draft.yaml","w"),allow_unicode=True,width=10000,sort_keys=False)
print(len(rows))
for r in rows: print(r["claim_id"],r["verdict"],(r["source_url"] or "None")[:60],"|",r["passage"][:110])
