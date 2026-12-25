"""One ordinary profile or branding value at a time in an initialized instance: which suites of the gate fail."""
import sys,subprocess,shutil,glob,os,re
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/home/user/ctipilot/tools'); import fork_sync as f
env={**os.environ,"JINA_API_KEYS":"","JINA_API_KEY":""}
P='config/org-profile.yaml'; B='config/branding.yaml'
SURF='''attack_surface:
  reviewed: "2026-12-20"
  components:
    - class: "network-edge"
      name: "Zed Gateway"
      vendor: "Zed"
      exposure: "internet-facing"
      criticality: "high"
  suppliers:
    - name: "Zed Hosting AG"
      relationship: "hoster"
      criticality: "high"
  services: []
'''
EXC='''scope_exclusions:
  - id: "zz-no-mainframe"
    name: "Mainframes"
    match:
      - "ZZ Mainframe OS"
    effect: "drop"
    reason: "None here"
    added: "2026-12-20"
    review_by: "2027-06-20"'''
def sub(a,b): return lambda t: t.replace(a,b,1) if a in t else sys.exit("no "+a)
def surf(t): i=t.index('attack_surface:\n  reviewed: ""'); j=t.index("  services: []\n",i)+len("  services: []\n"); return t[:i]+SURF+t[j:]
def val(*p,v): return lambda t: f.set_value(t,p,v)
V={
 "name":[(P,val("organization","name",v="Example Bank AG"))],
 "surface":[(P,surf)],
 "exclusions":[(P,sub("scope_exclusions: []",EXC))],
 "old watchlist":[(P,sub("  products: []",'  products:\n    - name: "Zed Gateway"\n      vendor: "Zed"\n      exposure: "internal"\n      criticality: "high"'))],
 "region germany":[(P,val("organization","home_region",v="germany"))],
 "region dach+press AT":[(P,val("organization","home_region",v="dach")),(P,sub('    country: ""\n    languages: []','    country: "AT"\n    languages:\n      - "de"'))],
 "sector finance":[(P,val("organization","sector",v="finance"))],
 "main_branch trunk":[(P,val("deployment","main_branch",v="trunk"))],
 "confirm none":[(P,val("deployment","confirm",v="none"))],
 "site_url":[(P,val("deployment","site_url",v="https://cti.bank.example/"))],
 "branding":[(B,val("site","name",v="Bank CTI")),(B,val("site","url",v="https://cti.bank.example/")),(B,val("site","github_repo",v=""))],
}
def one(k):
    d="/tmp/R2/m_"+re.sub(r"\W","_",k); shutil.rmtree(d,ignore_errors=True)
    subprocess.run(["git","clone","-q","/tmp/R2/down",d],check=True)
    for rel,fn in V[k]:
        t=open(f"{d}/{rel}").read(); open(f"{d}/{rel}","w").write(fn(t))
    out=[f"== {k}"]
    r=subprocess.run([sys.executable,"tools/compose_prompts.py","--write","--quiet"],cwd=d,capture_output=True,text=True,env=env)
    if r.returncode: out.append("compose: "+r.stderr[-300:])
    for t in sorted(glob.glob(d+"/tools/test_*.py"))+[d+"/site/test_build.py"]:
        if t.endswith("test_fork_sync.py"): continue
        r=subprocess.run([sys.executable,t],cwd=d,capture_output=True,text=True,env=env)
        if r.returncode: out.append(f"  FAIL {os.path.basename(t)}: "+" | ".join(x.strip()[:200] for x in (r.stdout+r.stderr).splitlines() if re.match(r"\s*(FAIL|·)",x))[:700])
    shutil.rmtree(d,ignore_errors=True)
    return "\n".join(out)
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(one,V): print(r,flush=True)
