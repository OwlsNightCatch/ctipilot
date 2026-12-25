"""Write the made-up attack surface into a scratch copy's profile. Never the repository's."""
import sys
from pathlib import Path
root=Path(sys.argv[1]); assert root!=Path("/home/user/ctipilot") and str(root).startswith("/tmp/")
p=root/"config/org-profile.yaml"; s=p.read_text()
old='''
attack_surface:
  reviewed: ""
  components: []
  suppliers: []
  services: []
'''
assert old in s
s=s.replace(old,"\n"+(Path(__file__).parent/"attack_surface.yaml").read_text().split("\n",1)[1]); p.write_text(s)
