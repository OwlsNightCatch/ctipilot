import sys,re,statistics as st
from pathlib import Path
R=Path('/home/user/ctipilot');sys.path.insert(0,str(R/'site'))
import content_model as cm
LINK=re.compile(r"\[([^\]\n]*)\]\((?:https?://)(?:[^()\s]|\([^()\s]*\))*\)")
CITE=re.compile(r"\s*\((?:(?:and |see |also )?\[[^\]\n]*\]\((?:https?://)(?:[^()\s]|\([^()\s]*\))*\)[;,]?\s*)+\)")
LABEL=re.compile(r"^\*\*(Exposure|Detection|Triage|Defender takeaway)[^*]*:\*\*\s*")
def wc(t): return len(re.sub(r"\s+"," ",LINK.sub(r"\1",t)).split())      # gate count
def plain(t): return re.sub(r"\s+"," ",LINK.sub(r"\1",CITE.sub("",t))).strip()
def rw(t): return len(plain(t).split())                                       # reader count, citation parentheses dropped
AB=r"(?<!e\.g)(?<!i\.e)(?<!vs)(?<!No)(?<!Inc)(?<!Dr)(?<!St)(?<!approx)(?<!cf)(?<!\bU\.S)"
def sents(t):
    return [s for s in re.split(AB+r"(?<=[.!?])[\"”')]*\s+(?=[A-Z0-9\"“`*(\[])",plain(t)) if s.strip()]
def parts(e):
    main,secs=cm.split_update_sections(e.get('body') or '')
    paras=[p.strip() for p in re.split(r"\n\s*\n",main.strip()) if p.strip()]
    lab={};nar=[]
    for p in paras:
        m=LABEL.match(p)
        if m: lab[m.group(1)]=p[m.end():]
        else: nar.append(p)
    return nar,lab,secs,main
def load(since,until='2026-12-31'):
    out=[]
    for d in sorted((R/'entries').iterdir()):
        if since<=d.name<=until:
            for f in sorted(d.glob('*.md')):
                e=cm.load_entry(f,R); e['id']=e.get('id') or f"{d.name}/{f.stem}"; e['_day']=d.name; out.append(e)
    return out
def q(v,p):
    v=sorted(v)
    return v[min(len(v)-1,int(p*len(v)))] if v else 0
def mp(v): return f"{int(st.median(v))}/{q(v,.9)}" if v else "-"
