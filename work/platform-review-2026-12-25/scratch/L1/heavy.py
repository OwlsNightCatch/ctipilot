import json,glob,re,collections
def cat(w):
    w=re.sub(r'\d{4}-\d\d-\d\dT\d{4}Z-(intel|audit)','RUN',w)
    w=re.sub(r'/home/user/ctipilot/','',w)
    for p in ['scope\\.','quote-bodies','bodies/','spawn\\.','slice\\.','prior_coverage_brief','findings\\.','claims\\.','review','tool-results','cti-run','quality-audit','CLAUDE.md','check-run-fixes','entry-template','\\.claude/agents','coverage_lookup','findings_digest','news-search','extract','probe','verify_close','gate']:
        if re.search(p,w): return w.split(':')[0]+' ~'+p
    return w[:70]
for kind in ('intel','audit'):
  agg=collections.defaultdict(collections.Counter);cnt=collections.defaultdict(collections.Counter);ch=collections.defaultdict(collections.Counter)
  for f in sorted(glob.glob('work/2026-12-*-%s/usage.json'%kind)):
    if f<'work/2026-12-14': continue
    for a in json.load(open(f))['agents']:
        n=a['name']; r='main' if n=='main' else re.match('[a-zA-Z]+',n)[0]
        for h in a['heavy']:
            k=cat(h['what']); agg[r][k]+=h['token_reads_est'];cnt[r][k]+=1;ch[r][k]+=h['chars']
  for r in agg:
    print('==',kind,r)
    for k,v in agg[r].most_common(12): print('  %5.1fM n=%d avgch=%d  %s'%(v/1e6,cnt[r][k],ch[r][k]/cnt[r][k],k))
