from common_u2 import *
import collections
A=load('2026-05-01')
print('deep dives by month',collections.Counter(e['_day'][:7] for e in A if e.get('deep_dive')))
bym=collections.defaultdict(list)
for e in A: bym[e['_day'][:7]].append(e)
for m,E in bym.items():
    ms=[wc(parts(e)[3]) for e in E]; al=[wc(e.get('body') or '')+len((e.get('summary')or'').split()) for e in E]
    print(m,len(E),'main',mp(ms),'500-550 share',round(sum(500<=x<=550 for x in ms)/len(ms),2),'body+sum',mp(al))
for since in ('2026-10-01','2026-12-12'):
    E=load(since)
    # paragraphs, sentence length
    pl=[];sl=[];sgt=0;first=[];maxs=[]
    for e in E:
        nar,lab,secs,main=parts(e)
        for p in nar: pl.append(rw(p))
        ss=[s for p in nar for s in sents(p)]
        L=[len(s.split()) for s in ss]; sl+=L; maxs.append(max(L or [0]))
    print(since,'narr paragraph words',mp(pl),'paras>100w',sum(x>100 for x in pl),len(pl),'sentence words',mp(sl),'share>35',round(sum(x>35 for x in sl)/len(sl),2),'>50',round(sum(x>50 for x in sl)/len(sl),2),'longest per entry',mp(maxs))
    # reading before action. body order: words and sentences before the takeaway / first labelled line
    b=[];bt=[];c=[];ct=[]
    for e in E:
        nar,lab,secs,main=parts(e)
        n=sum(rw(p) for p in nar); b.append(n); c.append(sum(len(sents(p)) for p in nar))
        t=n;tc=c[-1]
        for l in ('Exposure','Detection','Triage'):
            if l in lab: t+=rw(lab[l]); tc+=len(sents(lab[l]))
        if 'Defender takeaway' in lab: bt.append(t); ct.append(tc)
    print(' before first labelled line: sentences',mp(c),'words',mp(b),' before takeaway: sentences',mp(ct),'words',mp(bt), 'n',len(bt))
    print(' label presence',{l:sum(l in parts(e)[1] for e in E) for l in('Exposure','Detection','Triage','Defender takeaway')}, 'with actions',sum(bool(e.get('actions')) for e in E),'nact',collections.Counter(len(e.get('actions') or []) for e in E))
    sec=collections.Counter();U=[u for e in E for u in e.get('updates') or []]
    print(' updates',collections.Counter((u['type'],bool(u.get('internal'))) for u in U))
