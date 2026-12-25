"""Fetch CVE List, OpenCVE KB and EPSS records for every CVE of the entries discovered since DATE."""
import sys,re,glob,json,urllib.request,concurrent.futures as cf,os,yaml
since=sys.argv[1]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
rows={}
for f in glob.glob('/home/user/ctipilot/entries/*/*.md'):
    d=f.split('/')[-2]
    if d<since: continue
    fm=yaml.safe_load(open(f).read().split('\n---\n')[0].lstrip('-'))
    for c in fm.get('cves') or []:
        rows.setdefault(c['id'],{'entry':f.split('/')[-1],'disc':str(fm['discovered_at']),'prio':fm['priority'],'ap':fm.get('affected_products'),'cve':c})
def get(u):
    try:
        with urllib.request.urlopen(u,timeout=40) as r: return r.read()
    except Exception as e: return ('ERR '+str(e)).encode()
def one(c):
    y,n=c.split('-')[1:]; x=n[:-3]+'xxx'
    for k,u in (('cl',f'https://raw.githubusercontent.com/CVEProject/cvelistV5/main/cves/{y}/{x}/{c}.json'),('kb',f'https://raw.githubusercontent.com/opencve/opencve-kb/main/{y}/{c}.json')):
        p=f'{out}/{c}.{k}.json'
        if not os.path.exists(p): open(p,'wb').write(get(u))
with cf.ThreadPoolExecutor(12) as ex: list(ex.map(one,rows))
json.dump(rows,open(out+'/rows.json','w'),default=str); print(len(rows))
