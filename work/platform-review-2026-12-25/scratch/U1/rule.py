from lab import *
from collections import Counter
PT=lambda d:'tags' in d and ('patch-available' in d['tags'][0] or 'no-patch' in d['tags'][1])
def floor(x):
  d=x['d'];r=[]
  if 'exploited-first' in d or 'exploited-more' in d:r.append('exploited')
  if 'priority' in d and rk[d['priority'][1]]<rk[d['priority'][0]]:r.append('priority')
  if 'patch-status' in d or PT(d):r.append('fix')
  if 'action-added' in d or 'ia-title' in d:r.append('action')
  return r
def adm(x):
  d=x['d'];r=floor(x)
  if PT(d) or 'fixed' in d or 'patch-status' in d:r.append('fix')
  if 'affected' in d or 'products' in d or 'home' in d or d.get('L:Exposure',[0,0,0])[1]+d.get('L:Exposure',[0,0,0])[2]>=5:r.append('affected')
  if any(k in d for k in('action-added','action-changed','ia-title','ia-text')):r.append('action')
  if any(sum(d[k][1:])>=5 for k in('L:Detection','L:Triage') if k in d):r.append('check')
  return sorted(set(r),key=['exploited','priority','fix','action','affected','check'].index)
def rep(n,f):
  p=[bool(f(i,x)) for i,x in enumerate(u)];tp=sum(p[i] and lab(i)=='A' for i in range(201));print(f"{n:34} pos {sum(p):3} A {tp:3} V {sum(p[i] and lab(i)=='V' for i in range(201)):2} D {sum(p[i] and lab(i)=='D' for i in range(201)):2} prec {tp/max(1,sum(p)):.2f} rec {tp/110:.2f}")
if __name__=='__main__':
  rep('floor',lambda i,x:floor(x)); rep('admissible',lambda i,x:adm(x))
  hi=lambda x:rk[x['priority']]<2
  rep('floor|hi&adm',lambda i,x:floor(x) or hi(x) and adm(x))
  F=lambda *a:(lambda i,x:set(a)&set(x['fields'] or []))
  rep('fields cves/pri/ia/actions',F('cves','priority','immediate_action','actions'))
  rep('fields pri/ia/actions',F('priority','immediate_action','actions'))
  rep('fields actions&',lambda i,x:{'priority','immediate_action'}&set(x['fields']or[]) or 'actions' in (x['fields'] or []) and hi(x) or {'actions','cves'}<=set(x['fields'] or[]))
  print('A not admissible:',[i for i in A if not adm(u[i])]); print('D floor',[i for i in range(201) if lab(i)!='A' and floor(u[i])])
  print(Counter(k for x in u for k in floor(x)),Counter(k for x in u for k in adm(x)))
  print('A & (floor or hi):',sum(1 for i in A if floor(u[i]) or hi(u[i])))
  hm=[i for i,x in enumerate(u) if x['home']]; print('home',len(hm),Counter(lab(i) for i in hm))
  # per entry repeats
  c=Counter(x['id'] for x in u); print(c.most_common(8)); print(sum(1 for v in c.values() if v>=3))
