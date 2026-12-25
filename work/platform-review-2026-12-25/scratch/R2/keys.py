import sys,os,subprocess,tempfile
from pathlib import Path
sys.path.insert(0,'/home/user/ctipilot/tools')
import publish_run as P
d=Path(tempfile.mkdtemp()); g=lambda *a: subprocess.run(["git","-c","user.name=t","-c","user.email=t@t",*a],cwd=d,capture_output=True,text=True)
g("init","-q"); (d/"a").write_text("x\n"); g("add","-A"); g("commit","-qm","i")
V="FAKEsecretvalue-0123456789abcd"
def t(label,files,**env):
    for k,v in env.items(): os.environ[k]=v
    for f,c in files.items():
        p=d/f; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(c if isinstance(c,bytes) else c.encode())
    g("add","-A"); print(label, P.leaked_keys(d)); g("reset","-q","--hard")
    for k in env: os.environ.pop(k)
t("plain",{"w/f.md":f"x {V} y"},TEST_API_KEY=V)
t("in path",{f"w/{V}.html":"x"},TEST_API_KEY=V)
t("binary",{"w/f.bin":b"\0\0"+V.encode()},TEST_API_KEY=V)
t("two keys comma",{"w/f":"FAKEsecondkey-0123456789"},TEST_API_KEYS=V+",FAKEsecondkey-0123456789")
t("urlencoded/quoted",{"w/f":"k='"+V+"'"},TEST_API_KEY=V)
for n in ["DB_PASS","GH_PAT","AWS_ACCESS_KEY_ID","OPENAI_APIKEY","TOKEN","SERVICE_CREDENTIALS","api_key","AUTH_HEADER"]:
    t(n,{"w/f":V},**{n:V})
t("value quoted in env",{"w/f":V},TEST_API_KEY='"'+V+'"')
t("newline no eof / CRLF",{"w/f":V+"\r\n"},TEST_API_KEY=V)
t("short 15",{"w/f":V[:15]},TEST_API_KEY=V[:15])
t("Bearer",{"w/f":V},TEST_TOKEN="Bearer "+V)
t("prefix ok",{"w/f b/x":V},TEST_TOKEN=V)
