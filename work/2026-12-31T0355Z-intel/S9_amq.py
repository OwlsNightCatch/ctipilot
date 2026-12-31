import re, subprocess, sys
R = "2026-12-31T0355Z-intel"
ids = sys.argv[1:]
for c in ids:
    url = "https://activemq.apache.org/security-advisories.data/%s-announcement.txt" % c
    subprocess.run(["python3", "tools/fetch_source.py", "--run", R, "--max-chars", "100", "url", url], capture_output=True, text=True)
    p = subprocess.run(["python3", "tools/fetch_source.py", "--run", R, "cached", url], capture_output=True, text=True).stdout.strip().splitlines()
    path = [l for l in p if "quote-bodies" in l]
    if not path:
        print("==", c, "NO BODY", p[:2]); continue
    txt = open(path[-1].strip().split()[-1], encoding="utf-8").read()
    sev = re.search(r"Severity:\s*(\S+)", txt)
    aff = re.search(r"Affected versions:(.*?)Description:", txt, re.S)
    des = re.search(r"Description:(.*?)(Credit:|References:)", txt, re.S)
    a = " ".join(aff.group(1).split()) if aff else "?"
    d = " ".join(des.group(1).split()) if des else txt[:600]
    a = re.sub(r"- Apache ActiveMQ (All|Broker|Client|Web|Stomp|MQTT|AMQP)?[^-]*?(?=(- |$))", lambda m: "", a) if False else a
    print("==", c, "|", sev.group(1) if sev else "?", "|", a[-170:])
    print("  ", d[:430])
