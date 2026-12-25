from common_u2 import *
import collections,random,json,sys
URL=re.compile(r"\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)")
P={
'absence':r"\b(?:does not|do not|did not|has not|have not) (?:say|name|state|give|disclose|publish|identify|describe|specify|mention|report)|\bnames? no\b|\bgives? no\b|\bstates? no\b|\bno (?:source|party|cited|report|public|outlet|vendor)\b[^.;]{0,60}\b(?:names?|says?|states?|gives?|reports?|confirms?|describes?)|\bneither\b[^.;]{0,90}\bnor\b[^.;]{0,60}\b(?:names?|says?|states?|gives?|reports?)|\bhas published\b[^.;]*\bno\b|\b(?:is|are) not (?:known|disclosed|published|named)\b|\bundisclosed\b|\bno (?:vector|actor|attribution|victim|indicator)",
'relay':r"\b(?:relays?|relayed|restates?|restated|also reports?|adds? that|also says?|corroborates?|as [A-Z][\w .]+ (?:quotes?|reproduces?|reports?)|citing|told|quot(?:es|ed))\b",
'kev-cert':r"Known Exploited Vulnerabilit|\bKEV\b|\bEUVD\b|\b(?:CERT-FR|NCSC-CH|NCSC-NL|BSI|CERT-Bund|CERT-EU|ACN|CCB|BACS|NCSC Switzerland)\b[^.;]{0,60}\b(?:lists?|rates?|issued|published|restates?|relays?|warns?|repeats?|advis)",
'versions in prose':None,
'history':r"\b(?:previously|earlier (?:this|in)|in (?:January|February|March|April|May|June|July|August|September|October) (?:20\d\d)|since (?:at least )?20(?:1\d|2[0-5])|first (?:documented|reported|seen|observed|described|disclosed)|the (?:second|third|latest) (?:in|such|time)|formerly|was founded|dates? back|months? after|weeks? after|a year)\b",
'timeline':r"\b\d{1,2}:\d{2}\b|\b(?:on|since|from|until|by) (?:20\d\d-\d\d-\d\d|\d{1,2} (?:November|December|October|September))[^.;]*\b(?:and|then|until|to|before)\b[^.;]*(?:20\d\d-\d\d-\d\d|\d{1,2} (?:November|December|October|September))",
'who is':r",\s(?:a|an|the|one of)\s(?:[\w'’-]+\s){1,9}(?:vendor|provider|supplier|company|firm|maker|manufacturer|utility|operator|producer|platform|developer|agency|researcher|university|canton|city|tool|suite|library|plugin|framework|software|group)\b",
'numbers of scale':r"\b(?:over|about|around|more than|some|at least|nearly|roughly|up to)\s(?:[\d,]+|a (?:hundred|thousand|dozen)|hundreds|thousands|dozens|two|three|four|five|six|seven|ten)\b[^.;]{0,40}\b(?:devices|customers|organi[sz]ations|victims|sites|instances|servers|installs|downloads|people|records|users|hosts|companies|enterprises|repositories|accounts|systems|IP addresses|partners|packages|files|GB|TB|MB|employees)\b",
'credit':r"\b(?:credits?|credited|discovered by|reported by|found by|disclosed by|was published on|published (?:on|its|the)|revision|version 1\.\d|revised|updated (?:its|the)|last updated)\b",
'attribution colour':r"\b(?:agentic|AI-(?:assisted|generated|supported|driven|based)|tracks? (?:it|the|this)[^.;]{0,30} as|moderate confidence|low confidence|high confidence|attribut(?:es|ed|ion)|linked to|suspected|likely (?:a|the))\b",
}
VER=re.compile(r"\b\d+(?:\.\d+){1,}[\w.-]*|\b\d+\.\d+-\d+\.\d+")
random.seed(7)
for since in('2026-10-01','2026-12-12'):
    E=load(since);S=[];C=collections.Counter();W=collections.Counter();en=collections.defaultdict(set);ex=collections.defaultdict(list);cit=rep=adj=0;citp=[]
    dl=0;dlex=[]
    for e in E:
        nar,lab,secs,main=parts(e)
        fx=' '.join(str(c.get('fixed'))+' '+str(c.get('affected')) for c in e.get('cves') or [] if isinstance(c,dict))
        for p in nar+list(lab.values())+[s['body'] for s in secs]:
            for para in re.split(r'\n\s*\n',p):
                u=URL.findall(para); cit+=len(u); rep+=len(u)-len(set(u)); 
                adj+=sum(a==b for a,b in zip(u,u[1:]))
                citp.append(len(u))
        d=lab.get('Detection','')
        if re.search(r"(?:sources?|advisor(?:y|ies)|vendor|notice|bulletin|post|article)[^.;]{0,40}\b(?:gives?|states?|describes?|names?|publish\w*|provides?|contains?)\b[^.;]{0,20}\bno\b|\bno (?:source|cited)|there is no|nothing to hunt",d): dl+=1;dlex.append((e['id'],plain(d)[:160]))
        for p in nar:
            for s in sents(p):
                S.append(s);n=len(s.split());W['all']+=n
                for k,r in P.items():
                    hit = (len([v for v in VER.findall(s) if v in fx])>=3) if r is None else re.search(r,s)
                    if hit: C[k]+=1;W[k]+=n;en[k].add(e['id']);ex[k].append((e['id'],s))
    print(since,'narrative sentences',len(S),'entries',len(E))
    for k,v in C.most_common(): print(f"  {k:20} sentences {v} ({100*v/len(S):.0f}%) entries {len(en[k])} ({100*len(en[k])/len(E):.0f}%)")
    print('  citations',cit,'per entry',round(cit/len(E),1),'repeat of a URL already in the paragraph',rep,round(rep/cit,2),'directly after itself',adj,round(adj/cit,2))
    print('  detection lines that say there is nothing',dl);
    if since=='2026-12-12':
        for x in dlex[:8]:print('    ',x)
        for k in ex:
            print('##',k)
            for i,s in random.sample(ex[k],min(5,len(ex[k]))): print('   -',i[11:45],'|',s[:330])
