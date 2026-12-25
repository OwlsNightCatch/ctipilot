import sys; from pathlib import Path
R = Path(__file__).resolve().parents[4]; sys.path[:0] = [str(R / "tools"), str(R / "site")]
import check_run as cr, content_model as cm
x = [e for e in cm.collect_entries() if e["id"][:10] >= sys.argv[1]]
hit = [(e, cr._facts_only_in_the_lead(e)) for e in x]; hit = [h for h in hit if h[1]]
print(len(x), len(hit))
for e, a in hit[:int(sys.argv[2])]:
    t = " ".join(f"{e['headline']} | {e['summary']}".split()); i = t.find(a[0])
    print(e["id"][:55], a, "…", t[max(0, i - 60):i + 50])
