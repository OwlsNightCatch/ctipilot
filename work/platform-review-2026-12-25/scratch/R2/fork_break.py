import sys,json,os
sys.path.insert(0,'/home/user/ctipilot/tools')
import test_fork_sync as T, fork_sync as fs
from test_fork_sync import *
def sec(n): print("\n=== "+n)
def commit_down(p,msg="c"):
    git(p.down,"add","-A"); git(p.down,"commit","-qm",msg)

sec("A own_paths added after an earlier pull took the path")
with Pair() as p:
    write(p.up,{"tools/a.py":"a = 10\n","prompts/CHANGELOG.md":"## 4.2 — 2026 (x)\n"},"u2")
    print(run(p.down,"pull","--no-gate")[0]); commit_down(p,"pull1")
    print("check after pull",run(p.down,"check"))
    write(p.down,{fs.INSTANCE:p.read(fs.INSTANCE).replace("own_paths: []",'own_paths:\n  - "tools/a.py"')},"own")
    print("check after own_paths",run(p.down,"check"))
    write(p.down,{"entries/x/y.md":"fire\n"},"fire")
    print("later fire",run(p.down,"check"))

sec("B existing fork with own entries runs init --apply")
with Pair(init=False) as p:
    write(p.down,{"entries/2026-12-05/mine.md":"MINE\n","threat-model/events/mine.md":"m\n","config/org-profile.yaml":T.PROFILE.replace("Upstream Org","Bank")},"mine")
    print(run(p.down,"init","--apply","--upstream",p.url)); print("mine exists",(p.down/"entries/2026-12-05/mine.md").exists())

sec("C init in upstream clone with a proxy origin / ssh:// origin")
for u in ["http://local_proxy@127.0.0.1:41234/git/OwlsNightCatch/ctipilot","ssh://git@github.com/OwlsNightCatch/ctipilot.git","git@github.com:OwlsNightCatch/ctipilot.git","https://github.com/OwlsNightCatch/ctipilot","https://www.github.com/OwlsNightCatch/ctipilot.git"]:
    print(u, fs._norm_url(u)==fs._norm_url("https://github.com/OwlsNightCatch/ctipilot.git"))
with Pair(init=False) as p:
    print("no origin at all:",run(p.down,"init","--apply","--upstream",p.url)[0])

sec("D re-pull resets an earlier pull branch")
with Pair() as p:
    git(p.down,"branch","-M","main")
    write(p.up,{"tools/a.py":"a = 10\n"},"u2")
    run(p.down,"pull","--no-gate"); write(p.down,{"tools/instance/n.py":"local work\n"},"pull+work")
    b=git(p.down,"rev-parse","--abbrev-ref","HEAD").strip(); h=git(p.down,"rev-parse",b)
    git(p.down,"checkout","-q","main"); print(run(p.down,"pull","--no-gate")[1][:200]); print("branch kept:",git(p.down,"rev-parse",b)==h)

sec("E abandon a conflicted pull as instructed")
with Pair() as p:
    write(p.down,{"tools/a.py":"a = 7\n"},"local")
    write(p.up,{"tools/a.py":"a = 10\n","tools/new.py":"n\n"},"u2")
    rc,o=run(p.down,"pull"); print(rc,o)
    git(p.down,"checkout","--","."); print(git(p.down,"status","--porcelain"))

sec("F half solved marker")
with Pair() as p:
    write(p.down,{"tools/a.py":"a = 7\n"},"local")
    write(p.up,{"tools/a.py":"a = 10\n"},"u2")
    run(p.down,"pull"); t=p.read("tools/a.py"); 
    write(p.down,{"tools/a.py":t.replace("<<<<<<< this instance\n","")})
    rc,o=run(p.down,"pull","--continue","--no-gate"); print(rc,o[-300:]); print(p.read("tools/a.py"))

sec("G upstream manifest reclassifies entries as platform")
with Pair() as p:
    m=(ROOT/fs.MANIFEST).read_text().replace('  - path: "entries/"\n    class: "instance"','  - path: "entries/"\n    class: "platform"')
    write(p.up,{fs.MANIFEST:m,"entries/2026-12-22/up.md":"UPSTREAM\n"},"u2")
    rc,o=run(p.down,"pull","--no-gate"); print(rc,o[-600:]); print("came in",(p.down/"entries/2026-12-22/up.md").exists())

sec("H file<->dir swap, renamed, deleted")
with Pair() as p:
    write(p.up,{"tools/a.py":None,"tools/renamed.py":FILES["tools/a.py"]},"u2")
    write(p.down,{"tools/a.py":FILES["tools/a.py"]+"local=1\n"},"l")
    rc,o=run(p.down,"pull","--no-gate"); print(rc,o); print((p.down/"tools/renamed.py").exists(),(p.down/"tools/a.py").exists())
    rc,o=run(p.down,"pull","--continue","--no-gate"); print("continue",rc)
with Pair() as p:
    write(p.up,{"tools/d/x.py":"1\n"},"u1"); run(p.down,"pull","--no-gate"); commit_down(p)
    write(p.up,{"tools/d/x.py":None}); os.rmdir(p.up/"tools/d"); write(p.up,{"tools/d":"file\n"},"u2")
    try: print(run(p.down,"pull","--no-gate"))
    except Exception as e: print("CRASH",repr(e)); print(git(p.down,"status","--porcelain"))

sec("I untracked ignored? user untracked file at upstream new path; also gitignored local file")
with Pair() as p:
    write(p.down,{".gitignore":"tools/secret.py\n"},"ign"); write(p.down,{"tools/secret.py":"mine\n"})
    write(p.up,{"tools/secret.py":"theirs\n"},"u2")
    rc,o=run(p.down,"pull","--no-gate"); print(rc,o[-700:],p.read("tools/secret.py"))

sec("J profile: value changed by upstream, comment, threat model record, intel, registry, state new")
with Pair() as p:
    write(p.down,{"config/org-profile.yaml":p.read("config/org-profile.yaml").replace("Upstream Org","Bank"),"docs/decisions/0001-x.md":"d\n","threat-model/scenarios/s.md":"local\n"},"l")
    write(p.up,{"config/org-profile.yaml":T.PROFILE.replace("Upstream Org","NEW")+"attack_surface:\n  enabled: true\n  max: 9\n  name: Swiss\n  components:\n    - class: x\n      name: secretprod\n",
      "threat-model/scenarios/s.md":"UP\n","threat-model/requirements/pir.md":"UP\n","intel/2026-12-01/drop.pdf":"UP\n","entities/registry.yaml":"schema: 1\nentities:\n  - key: up\n","state/new.json":"{}\n","state/threat_model.json":"{}\n","docs/audits/a.md":"UP\n","docs/decisions/0001-x.md":"UP\n",".claude/rules/instance-a.md":"UP\n","config/instance.yaml":"upstream_url: evil\nsynced_commit: x\n","retros/a/b.md":"UP\n"},"u2")
    rc,o=run(p.down,"pull","--no-gate"); print(rc,o); print(git(p.down,"status","--porcelain","-uall")); print(p.read("config/org-profile.yaml")); print(p.read("threat-model/scenarios/s.md"),p.read("docs/decisions/0001-x.md"))

sec("K unrelated memory: new upstream memory with operator content; lessons conflict")
with Pair() as p:
    write(p.up,{".claude/memory/lessons.md":"- ONE changed\n"},"u"); write(p.down,{".claude/memory/lessons.md":"- one mine\n"},"l")
    rc,o=run(p.down,"pull","--no-gate"); print(rc,o[:500]); print(p.read(".claude/memory/lessons.md"))
