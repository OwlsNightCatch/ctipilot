"""publish_run.py push in every deployment mode and on wrong branches, against a bare origin: what lands where."""
import sys,subprocess,tempfile,shutil,os
from pathlib import Path
R='/home/user/ctipilot'; E={**os.environ,"GIT_AUTHOR_NAME":"t","GIT_AUTHOR_EMAIL":"t@t","GIT_COMMITTER_NAME":"t","GIT_COMMITTER_EMAIL":"t@t"}
sys.path.insert(0,R+'/tools'); import fork_sync as f
def sh(d,*a): return subprocess.run(a,cwd=d,capture_output=True,text=True,env=E)
def case(label,dep,branch,default="main",breakit=False,old=False,arg=()):
    t=Path(tempfile.mkdtemp(prefix="pm")); o=t/"o.git"; w=t/"w"
    sh(t,"git","init","-q","--bare",str(o)); sh(t,"git","init","-q","-b",default,str(w))
    shutil.copytree(R+"/tools",w/"tools",ignore=shutil.ignore_patterns("__pycache__")); shutil.copytree(R+"/site",w/"site",ignore=shutil.ignore_patterns("_site","__pycache__")); (w/"config").mkdir()
    if old:
        for n in ("publish_run.py","run_record.py"): (w/"tools"/n).write_text(sh(R,"git","show","HEAD:tools/"+n).stdout)
    p=open(R+"/config/org-profile.yaml").read()
    for k,v in dep.items(): p=f.set_value(p,("deployment",k),v)
    if breakit: p=p.replace("profile_version","profile_versionx",1)+"\nnonsense: [\n"
    (w/"config/org-profile.yaml").write_text(p); (w/".gitignore").write_text("__pycache__\n")
    sh(w,"git","add","-A"); sh(w,"git","commit","-qm","i"); sh(w,"git","remote","add","origin",str(o)); sh(w,"git","push","-q","origin",default)
    if branch!=default: sh(w,"git","checkout","-qb",branch)
    rid="2026-12-25T0355Z-intel"; q=w/f"runs/2026-12-25/{rid}.md"; q.parent.mkdir(parents=True); shutil.copy(f"{R}/runs/2026-12-25/{rid}.md",q)
    (t/"m").write_text("msg\n")
    r=sh(w,sys.executable,"tools/publish_run.py","--root",str(w),rid,"push","--skip-checks","--message-file",str(t/"m"),*arg)
    refs=sh(o,"git","for-each-ref","--format=%(refname:short)").stdout.split(); has=[x for x in refs if sh(o,"git","cat-file","-e",f"{x}:runs/2026-12-25/{rid}.md").returncode==0]
    print(f"{label:38} rc={r.returncode} record on {has} | {(r.stdout+r.stderr).strip()[-160:]!r}"); shutil.rmtree(t)
C="claude/x-y"
case("old tool, default",{},C,old=True); case("new tool, default",{},C)
case("confirm main",{"confirm":"main"},C); case("confirm none",{"confirm":"none"},C)
case("on main, default",{},"main"); case("main_branch trunk, on trunk",{"main_branch":"trunk"},"trunk","trunk")
case("trunk repo, main_branch unset, on trunk",{},"trunk","trunk"); case("trunk set, broken profile, on trunk",{"main_branch":"trunk"},"trunk","trunk",breakit=True)
case("main_branch typo",{"main_branch":"mian"},C); case("typo, on main",{"main_branch":"mian"},"main")
