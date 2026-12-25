import sys,yaml,re,pathlib,json
R=pathlib.Path('/home/user/ctipilot')
def load():
    out=[]
    for p in sorted((R/'entries').glob('*/*.md')):
        t=p.read_text()
        m=re.match(r'---\n(.*?)\n---\n(.*)',t,re.S)
        try: fm=yaml.load(m.group(1),Loader=getattr(yaml,'CSafeLoader',yaml.SafeLoader))
        except Exception as e: print('bad',p,e,file=sys.stderr); continue
        fm['_id']=str(p.relative_to(R/'entries'))[:-3]; fm['_body']=m.group(2); fm['_raw']=t
        out.append(fm)
    return out
