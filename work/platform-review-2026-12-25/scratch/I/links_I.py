import re,os,glob,subprocess
files=['CLAUDE.md','README.md']+glob.glob('docs/*.md')+glob.glob('.claude/**/*.md',recursive=True)+[p for p in glob.glob('prompts/*.md') if 'CHANGELOG' not in p]+['intel/README.md','entries/README.md','runs/README.md','entities/README.md','attack/README.md']
heads={}
def slug(h): return re.sub(r'[^\w\- ]','',re.sub(r'[`*]','',h.lower())).strip().replace(' ','-')
def anchors(p):
    if p not in heads: heads[p]={slug(l.lstrip('#').strip()) for l in open(p,encoding='utf8') if l.startswith('#')}
    return heads[p]
for f in files:
    if not os.path.exists(f): continue
    for i,l in enumerate(open(f,encoding='utf8'),1):
        for m in re.finditer(r'\]\(([^)\s]+)\)',l):
            u=m.group(1)
            if re.match(r'https?:|mailto:|<|\{',u) or '…' in u or 'YYYY' in u: continue
            p,_,a=u.partition('#'); t=os.path.normpath(os.path.join(os.path.dirname(f),p)) if p else f
            if not os.path.exists(t): print('LINK',f,i,u)
            elif a and t.endswith('.md') and a not in anchors(t): print('ANCH',f,i,u)
        for m in re.finditer(r'`((?:tools|prompts|docs|site|state|config|\.claude)/[\w./\-]+\.(?:py|md|json|yaml|sh|js|yml))`',l):
            if not os.path.exists(m.group(1)): print('PATH',f,i,m.group(1))
