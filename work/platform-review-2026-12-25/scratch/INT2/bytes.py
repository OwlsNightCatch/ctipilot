"""Refresh the byte table and the CLAUDE.md size of the CHANGELOG's head entry."""
import re, subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[4]; p=R/'prompts/CHANGELOG.md'; t=p.read_text()
i=t.index('## 4.158'); j=t.index('## 4.157'); h=t[i:j]
size=lambda f:f"{len((R/f).read_bytes()):,}"
head=lambda f:f"{len(subprocess.run(['git','show','HEAD:'+f],cwd=R,capture_output=True,check=True).stdout):,}"
h=re.sub(r"^\| `([^`]+\.md)` \| [\d,]+ \| [\d,]+ \|",lambda m:print(m[1],head(m[1]),size(m[1])) or f"| `{m[1]}` | {head(m[1])} | {size(m[1])} |",h,flags=re.M)
h=re.sub(r"(`CLAUDE\.md` falls from )[\d,]+ to [\d,]+ bytes",lambda m:f"{m[1]}{head('CLAUDE.md')} to {size('CLAUDE.md')} bytes",h)
p.write_text(t[:i]+h+t[j:])
print(h.count('\n'),'lines', len(h))
