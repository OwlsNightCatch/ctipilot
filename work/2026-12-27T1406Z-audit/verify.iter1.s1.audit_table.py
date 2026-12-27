import yaml, re, glob, subprocess, collections
R='2026-12-27T1406Z-audit'
def load(path):
    t=open(path).read()
    fm=t.split('---\n',2)[1]
    return yaml.safe_load(fm), t.split('---\n',2)[2]
rep=open('docs/audits/2026-12-27-quality-audit.md').read()
rows={}
for line in rep.splitlines():
    m=re.match(r'\| (2026-\S+) \| ([a-z-]+) \| (.*) \| `([a-z]+)`( \(internal\))? \|$',line)
    if m: rows[m.group(1)]=(m.group(2),m.group(3),m.group(4),bool(m.group(5)))
print('table rows',len(rows))
rec=yaml.safe_load(open('runs/2026-12-27/2026-12-27T1406Z-audit.md').read().split('---\n')[1])
ids=rec['updated_entry_ids']
print('record ids',len(ids),'missing in table',[i for i in ids if i not in rows],'extra',[i for i in rows if i not in ids])
c=collections.Counter(); ci=0; vc=collections.Counter(); diffs=[]
for i,(verdict,text,typ,internal) in rows.items():
    fm,body=load(f'entries/{i}.md')
    u=[x for x in fm.get('updates') or [] if x.get('run_id')==R]
    if len(u)!=1: diffs.append((i,'records',len(u))); continue
    u=u[0]; c[u['type']]+=1; ci+=bool(u.get('internal')); vc[verdict]+=1
    if u['type']!=typ: diffs.append((i,'type',typ,u['type']))
    if bool(u.get('internal'))!=internal: diffs.append((i,'internal',internal,u.get('internal')))
    s=' '.join(u['summary'].split())
    norm=lambda x:x.replace('\\|','|')
    if norm(text)!=s and not s.startswith(norm(text)):
        diffs.append((i,'text',text,s[:300]))
print(c,ci,vc)
for d in diffs: print(d)
new=subprocess.run(['git','diff','--name-only','--diff-filter=A','HEAD~0','--','entries'],capture_output=True,text=True).stdout.split()
