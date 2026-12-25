"""CNA records where one product has several affected ranges that all start at 0: a fixed release of the lower branch falls into the range of the higher one."""
import json,glob,sys,collections as C
n=0;hit=C.Counter();cv=set();patch=C.Counter();plat=set()
for f in glob.glob(sys.argv[1]+'/*.cl.json'):
    if open(f).read(3)=='ERR': continue
    n+=1; c=f.split('/')[-1][:-8]
    for x in json.load(open(f))['containers']['cna']['affected']:
        u={v.get('lessThan') or v.get('lessThanOrEqual') for v in x.get('versions',[]) if v['status']=='affected' and v['version'] in('0','*','unspecified','n/a') and (v.get('lessThan') or v.get('lessThanOrEqual')) not in(None,'*')}
        if len(u)>1: hit[(x.get('vendor'),x['product'])]+=1; cv.add(c)
        if x.get('platforms'): plat.add(c)
print(n,'records,',len(cv),'CVEs with the branch trap'); print(hit.most_common(14)); print('platforms stated',len(plat))
