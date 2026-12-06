import re,subprocess,glob,yaml,sys
R="2026-12-06T1406Z-audit"
checks={
 "nginx-nginx2root":["37.3.1.1","37.0.9.1","4976","1.30.8","1.31.10","2026-11-18","CVE-2026-123634"],
 "cve-2026-73570-zimbra":["2026-07-28","2026-08-13","2026-07-20","July 28","28 July","Jul 28","13 August","August 13","20 July","July 20"],
 "codesys-control":["9.3","VDE-2026-116","2026-12-04","December 4","4 December"],
 "cacti-1-2-31":["216","1.2.32"],
 "azure-api-management":["9.8","November 19","19 November","2026-11-19"],
 "deadtag":["660"],
 "vbulletin2shell":["2026-12-04","2026-11-19"],
 "danfoss":["800A","2026-11-02","2026-11-09","2026-11-11","11 November","November 11","Revolutionary Guard","Shahid Kaveh"],
 "cve-2026-99362-nfs2root":["2026-11-19","2026-11-28","19 November","28 November"],
 "bacs-first":["2026-11-26","26 November","2026-12-02","2 December"],
}
for key,toks in checks.items():
    f=glob.glob(f"entries/*/*{key}*.md")[0]
    t=open(f).read()
    urls=sorted(set(re.findall(r'https?://[^\s)\]>"\'`,]+',t)))
    print("##",key,len(urls),"urls")
    for u in urls:
        r=subprocess.run(["python3","tools/fetch_source.py","--run",R,"cached",u],capture_output=True,text=True)
        if r.returncode!=0: continue
        p=r.stdout.strip().splitlines()[0]
        try: txt=open(p,errors="ignore").read()
        except Exception: continue
        hit=[k for k in toks if k in txt]
        if hit: print("  ",u[:90],hit)
