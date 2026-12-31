import sys, re, pypdf
r = pypdf.PdfReader(sys.argv[1])
out = []
for i, p in enumerate(r.pages):
    out.append("\n=== PAGE %d ===\n" % (i + 1) + (p.extract_text() or ""))
open(sys.argv[2], "w", encoding="utf-8").write("".join(out))
print(len(r.pages))
