import json, subprocess, datetime, re
R = "2026-12-31T0355Z-intel"
for lst, dom in (("users","artemis.apache.org"),("users","airflow.apache.org"),("dev","answer.apache.org"),("user","beam.apache.org")):
    url = "https://lists.apache.org/api/stats.lua?list=%s&domain=%s&d=lte%%3D10d" % (lst, dom)
    subprocess.run(["python3","tools/fetch_source.py","--run",R,"--max-chars","100","url",url],capture_output=True,text=True)
    p = subprocess.run(["python3","tools/fetch_source.py","--run",R,"cached",url],capture_output=True,text=True).stdout.splitlines()
    path = [l for l in p if "quote-bodies" in l]
    if not path:
        print("==",lst,dom,"NO BODY"); continue
    d = json.loads(open(path[-1].split()[-1],encoding="utf-8").read().split("\n",1)[1])
    rows = [e for e in d.get("emails",[]) if re.search(r"CVE-\d{4}-\d+", e.get("subject","")) and not e.get("subject","").lower().startswith("re:")]
    print("==",lst,dom,len(rows),"CVE mails of",len(d.get("emails",[])))
    for e in sorted(rows,key=lambda x:x["epoch"]):
        print("  ",datetime.datetime.fromtimestamp(e["epoch"],datetime.timezone.utc).strftime("%m-%d"),e["mid"][:34],e["subject"][:150])
