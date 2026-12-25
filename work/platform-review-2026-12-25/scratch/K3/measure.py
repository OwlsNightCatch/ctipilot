"""Entries that would WARN per class of the word budget if the cut-over did not exist."""
import sys
from collections import Counter
from pathlib import Path
R = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(R / "tools"), str(R / "site")]
import word_budget as wb, content_model as cm
es = cm.collect_entries()
for since in ("2026-05-01", "2026-10-01", "2026-12-12"):
    x = [e for e in es if e["id"][:10] >= since]
    c, big, stage = Counter(), 0, 0
    for e in x:
        c.update({k for k, _ in wb.over(e)})
        n, b = wb.main_count(e); big += n > 1.5 * b
        stage += b in (180, 300, 360)
    anyw = sum(bool(wb.over(e)) for e in x)
    print(since, len(x), "entries,", anyw, "with a WARN, main over 1.5x:", big, "staged:", stage, dict(c.most_common()))
