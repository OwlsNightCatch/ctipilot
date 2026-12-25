import sys,json
sys.path.insert(0,'/home/user/ctipilot/tools')
import test_fork_sync as T, fork_sync as fs
from test_fork_sync import *
def sec(n): print("\n=== "+n)
sec("L memory index: upstream edits the line next to a pruned directive")
with Pair() as p:
    write(p.up,{".claude/memory/MEMORY.md":"# Memory\n\n- [Orders](operator-directive-1.md): x\n- [Lessons](lessons.md): y, reworded\n"},"u")
    rc,o=run(p.down,"pull","--no-gate"); print(rc,p.read(fs.MEMORY_INDEX))
sec("M upstream retires a memory lesson / removes source; local edit lists")
with Pair() as p:
    s=json.loads(json.dumps(T.SOURCES)); s["sources"]=s["sources"][:1]; write(p.up,{"sources/sources.json":json.dumps(s,indent=1)+"\n"},"u")
    rc,o=run(p.down,"pull","--no-gate"); print(rc,o[-700:-300]); print([x["id"] for x in json.loads(p.read("sources/sources.json"))["sources"]])
sec("N local branch 'claude/upstream' and a deleted platform file downstream")
with Pair() as p:
    write(p.down,{"tools/a.py":None},"del"); write(p.up,{"tools/a.py":"a=99\n"},"u"); rc,o=run(p.down,"pull","--no-gate"); print(rc,o[:500])
sec("O whole-file binary/CRLF")
with Pair() as p:
    write(p.down,{"tools/a.py":FILES["tools/a.py"].replace("\n","\r\n")},"crlf"); write(p.up,{"tools/a.py":FILES["tools/a.py"]+"f=1\n"},"u"); rc,o=run(p.down,"pull","--no-gate"); print(rc,o[:400])
sec("P downgrade by --ref older")
with Pair() as p:
    first=git(p.up,"rev-parse","HEAD").strip(); write(p.up,{"tools/a.py":"a=99\n"},"u"); run(p.down,"pull","--no-gate"); git(p.down,"add","-A"); git(p.down,"commit","-qm","p"); rc,o=run(p.down,"pull","--no-gate","--ref",first); print(rc,o[:200])
sec("Q workflow by-hand pulled, then own_paths as gitlab example says")
with Pair() as p:
    write(p.up,{".github/workflows/deploy.yml":"deploy: 2\n"},"u"); run(p.down,"pull","--no-gate","--by-hand"); git(p.down,"add","-A"); git(p.down,"commit","-qm","p")
    write(p.down,{fs.INSTANCE:p.read(fs.INSTANCE).replace("own_paths: []",'own_paths:\n  - ".github/workflows/"')},"own"); print(run(p.down,"check"))
sec("R commit pull with a fire's output already merged into history: can it ever pass again")
with Pair() as p:
    write(p.up,{"tools/a.py":"a=99\n"},"u"); run(p.down,"pull","--no-gate"); write(p.down,{"entries/x/y.md":"f\n"},"both"); git(p.down,"revert","--no-edit","HEAD"); print(run(p.down,"check"))
