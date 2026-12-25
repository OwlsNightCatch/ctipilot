import json
A=[1,2,3,4,5,9,10,11,12,13,15,16,21,23,24,25,26,27,28,29,37,39,42,43,44,45,48,50,52,53,54,58,59,60,64,65,74,75,78,81,82,84,86,87,92,93,94,95,96,99,100,103,104,106,107,110,111,112,113,119,120,121,127,129,130,131,132,133,134,136,137,138,140,141,142,145,147,148,150,151,152,154,157,158,161,162,164,165,167,168,169,170,172,174,175,178,181,182,183,184,187,189,190,192,193,194,195,196,197,198]
V=[7,8,20,22,38,46,47,51,61,63,70,76,80,85,108,117,122,123,143,144,163,166,177,200]
u=json.load(open('/tmp/U1/upd201.json'))
lab=lambda i:'A' if i in A else 'V' if i in V else 'D'
rk={'critical':0,'high':1,'notable':2,'routine':3}
def reasons(x,J=0.9,det=20,exp=99):
  d=x['d'];r=[]
  if 'exploited-first' in d or 'exploited-more' in d: r.append('exploited')
  if 'priority' in d and rk[d['priority'][1]]<rk[d['priority'][0]]: r.append('priority')
  if 'ia-title' in d: r.append('immediate')
  if 'action-added' in d or ('action-changed' in d and d['action-changed'][2]<J): r.append('action')
  if 'patch-status' in d: r.append('fix')
  if ('L:Detection' in d and d['L:Detection'][1]>=det) or ('L:Triage' in d and d['L:Triage'][1]>=det): r.append('check')
  if 'L:Exposure' in d and d['L:Exposure'][1]>=exp: r.append('exposure')
  return r
if __name__=='__main__':
  from collections import Counter
  print(Counter(lab(i) for i in range(len(u))))
  for cr in rk: print(cr,Counter(lab(i) for i,x in enumerate(u) if x['priority']==cr))
  for J in(0.95,.9,.85,.8,.7,.6):
   for det in(15,25,999):
    for ex in (10,20,99):
     p=[bool(reasons(x,J,det,ex)) for x in u]
     tp=sum(p[i] and lab(i)=='A' for i in range(201));n=sum(p);a=sum(lab(i)=='A' for i in range(201))
     print(J,det,ex,'pos',n,'prec',round(tp/n,2),'rec',round(tp/a,2))
