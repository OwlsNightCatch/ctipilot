import io,contextlib,re,sys,subprocess,statistics
sys.path.insert(0,'.')
from common_u2 import *
src=open('build_rw.py').read().replace("    rows.append(","    BUILT.append((old,e));rows.append(")
BUILT=[]
with contextlib.redirect_stdout(io.StringIO()): exec(src,globals())
f=lambda e:len(e['headline'].split())+len(sents(e['summary'])[0].split())+sum(len(a.split()) for a in e['actions'])+rw(parts(e)[1].get('Defender takeaway',''))+rw(parts(e)[1].get('Exposure',''))
t='| Entry | Priority, kind | Words | Main | Sections | First screen | Claims | Citations |\n|---|---|---|---|---|---|---|---|\n'
for r,(a,b) in zip(rows,BUILT):
    t+=f"| {r[0]} | {r[1]}, {r[2]} | {r[3]:,} to {r[4]} | {r[5]} to {r[6]} | {r[7] or 'none'}{f' to {r[8]}' if r[7] else ''} | {f(a)} to {f(b)} | {r[9]} to {r[10]} | {r[11]} to {r[12]} |\n"
S=[sum(x) for x in zip(*[r[3:13] for r in rows])]
T=open('report_template.md').read()
def show(e):
    o=f"**Title:** {e['title']}\n\n**Headline:** {e['headline']}\n\n**Summary:** {' '.join(e['summary'].split())}\n\n"
    if e.get('immediate_action'): o+=f"**Immediate action:** {' '.join(e['immediate_action']['action'].split())}\n\n"
    o+=''.join(f"**Action {i}:** {a}\n\n" for i,a in enumerate(e['actions'],1))+f"**Sourcing note:** {e['sourcing_note']}\n\n"+e['body'].strip()
    return '\n'.join('> '+l if l else '>' for l in o.replace('\n## ','\n#### ').splitlines())
def pick(k): return next(i for i,r in enumerate(rows) if k in r[0])
p,v=pick('papercut'),pick('vite')
import patch
out=subprocess.run([sys.executable,'patch.py'],capture_output=True,text=True,check=True).stdout.splitlines()
b='| Id | File | Cut | Add | Net |\n|---|---|---|---|---|\n'
for l in out:
    m=re.match(r'(.{20}) (\S+)\s+cut\s+(\d+) add\s+(\d+) net ([+-]\d+)',l)
    if m: b+=f"| {m[1].strip()} | `{m[2]}` | {int(m[3]):,} | {int(m[4]):,} | {m[5]} |\n"
tot=-int(out[-1].split()[-1])
b+=''.join(f"| **Sum** | `{m[0]}` | {int(m[1]):,} | {int(m[2]):,} | {m[3]} |\n" for m in (l.split() for l in out[-4:-1]))
ps=''
for pid,file,a,end,new in patch.P:
    where=f"`{file}`, "+(f"from the line starting \"{a}\" up to the line starting \"{end}\"" if end else f"the line starting \"{a}\"")
    if isinstance(new,tuple):
        ps+=f"**{pid}** ({where}). Cut:\n\n````text\n{new[0].strip()}\n````\n\n"+(f"Add in its place:\n\n````text\n{new[1].strip()}\n````\n\n" if new[1] else "Add nothing.\n\n")
    else: ps+=f"**{pid}** ({where}). Replace all of it with:\n\n````text\n{new.strip()}\n````\n\n"
R_={'NEWSUM':f'{S[1]:,}','NETCUT':f'{tot:,}','TABLE':t.strip(),'TOTALS':f"words {S[0]:,} to {S[1]:,} (minus {1-S[1]/S[0]:.0%}), main analysis {S[2]:,} to {S[3]:,}, sections {S[4]:,} to {S[5]}, claims {S[6]} to {S[7]} (minus {1-S[7]/S[6]:.0%}), citations {S[8]} to {S[9]}.",'MED':f'{statistics.median(r[4] for r in rows):.0f}',
 'W1':f'{rows[p][3]} to {rows[p][4]} words','W2':f'{rows[v][3]} to {rows[v][4]} words','OLD1':show(BUILT[p][0]),'NEW1':show(BUILT[p][1]),'OLD2':show(BUILT[v][0]),'NEW2':show(BUILT[v][1]),'BYTES':b.strip(),'PATCHES':ps.strip()}
for k,x in R_.items(): T=T.replace(f'@@{k}@@',x)
assert '@@' not in T
T=T.replace('`agents/cti-verification.md`','`.claude/agents/cti-verification.md`')
Path('../../wave3/U2.md').write_text(T)
own=open('report_template.md').read();print('em dash in own text',own.count('—'),'semicolons',[l[:120] for l in own.splitlines() if ';' in l])
