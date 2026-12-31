import json, sys, subprocess, re, textwrap
R = "2026-12-31T0355Z-intel"
ids = sys.argv[1:]
for i in ids:
    url = "https://lists.apache.org/api/thread.lua?id=" + i
    subprocess.run(["python3", "tools/fetch_source.py", "--run", R, "--max-chars", "100", "url", url],
                   capture_output=True, text=True)
    p = subprocess.run(["python3", "tools/fetch_source.py", "--run", R, "cached", url], capture_output=True, text=True).stdout.strip().splitlines()
    path = [l for l in p if "quote-bodies" in l]
    if not path:
        print("==", i, "NO CACHE", p[:3]); continue
    path = path[-1].strip().split()[-1]
    raw = open(path, encoding="utf-8").read().split("\n", 1)[1]
    try:
        t = json.loads(raw)["thread"]
    except Exception as e:
        print("==", i, "PARSE FAIL", e, raw[:200]); continue
    body = t.get("body", "")
    body = body.split("---------------------------------------------------------------------")[0]
    print("==", i, "|", t.get("subject"), "|", t.get("list"), "| epoch", t.get("epoch"), "| children", len(t.get("children") or []))
    print(body.strip()[:2200])
    print()
