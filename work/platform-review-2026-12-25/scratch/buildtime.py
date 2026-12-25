import sys,time,tempfile
from pathlib import Path
sys.path.insert(0,'site')
import build
with tempfile.TemporaryDirectory() as d:
    build.OUT=Path(d)/'_site'
    t=time.time(); rc=build.main(); print('fresh rc',rc,round(time.time()-t,1),'s',sum(1 for _ in build.OUT.rglob('*')))
