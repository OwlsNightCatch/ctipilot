import re, sys
from pathlib import Path
R = Path("/home/user/ctipilot")
FILES = ["prompts/cti-run.md","prompts/quality-audit.md","prompts/verification.md","prompts/research-missions.md",
 "prompts/check-run-fixes.md","prompts/entry-template.md",".claude/agents/cti-research.md",".claude/agents/cti-verification.md"]
V = r"v\d\.\d+"
for f in FILES:
    p = R/f; out=[]; prot=False
    for i, line in enumerate(p.read_text().split("\n")):
        if "ORG-PROFILE:BEGIN" in line: prot=True
        if not prot and "Prompt version:" not in line:
            line = re.sub(rf"(?<=\S) \({V}(?:, {V})*\)", "", line)
            line = re.sub(rf"^\({V}: ", "(", line)
            line = re.sub(rf"\({V}(?:, {V})*[:,] ", "(", line)
            line = re.sub(rf", {V}(?=[),:])", "", line)
        if "ORG-PROFILE:END" in line: prot=False
        out.append(line)
        if "Prompt version:" not in line:
            for m in re.finditer(rf"\b{V}\b", line):
                print(f"{f}:{i+1}: …{line[max(0,m.start()-90):m.end()+60]}")
    p.write_text("\n".join(out))
