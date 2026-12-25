import sys, json, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import build, feed_v5
t0 = time.time()
TARGETS = {e.name and f"{d.name}/{e.stem}" for d in (build.ROOT / "entries").glob("2026-1[12]-*") for e in d.glob("*.md")}
feed_v5.install(build, TARGETS)
class Done(Exception): pass
bk = {}
real_book = build.build_briefbook
def book(*a, **k):
    bk["b"] = real_book(*a, **k); return bk["b"]
build.build_briefbook = book
build.render_day_page = lambda *a, **k: ""  # speed
real_emit = build.atomic_write_text
def w(p, s, *a, **k):
    if s == "": return None
    return real_emit(p, s, *a, **k)
build.atomic_write_text = w
def stop(*a, **k):
    real_emit(build.OUT / "data" / "timeline.json", json.dumps(build.briefbook_timeline(bk["b"]), sort_keys=True)); raise Done
build.render_changes_page = stop
try: build.main()
except Done: print("proto built", round(time.time() - t0), "s")
