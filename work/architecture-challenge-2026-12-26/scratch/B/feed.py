import sys,re,xml.etree.ElementTree as ET
from datetime import datetime
from email.utils import parsedate_to_datetime
def items(f):
    r=ET.fromstring(open(f,'rb').read())
    o=[]
    for e in r.iter():
        t=e.tag.split('}')[-1]
        if t in('item','entry'):
            d={}
            for c in e:
                k=c.tag.split('}')[-1]
                d.setdefault(k,(c.text or c.get('href') or '').strip())
            s=d.get('published') or d.get('pubDate') or d.get('date') or d.get('updated') or ''
            try: dt=datetime.fromisoformat(s.replace('Z','+00:00'))
            except Exception:
                try: dt=parsedate_to_datetime(s)
                except Exception: dt=None
            o.append((dt,d))
    return o
if __name__=='__main__':
    for f in sys.argv[1:]:
        it=items(f); ds=[str(x[0])[:10] for x in it if x[0]]
        print('##',f,len(it),min(ds or ['-']),max(ds or ['-']))
        for dt,d in it:
            if dt and '2026-12-04'<=str(dt)[:10]<='2026-12-21':
                txt=re.sub(r'<[^>]+>|\s+',' ',(d.get('description') or d.get('summary') or d.get('content') or ''))
                print(str(dt)[:16],'|',d.get('title','')[:130],'|',d.get('link','')[-70:])
