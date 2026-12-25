import m,re
for e in m.E:
    y=e['y']
    st=[c for c in y.get('cves') or [] if set(c.get('status') or [])&{'exploited','cisa-kev'}]
    if st or 'actively-exploited' in (y.get('tags') or []):
        print(e['id'][:80],'|',y['kind'],y['priority'],'|',[ (c['id'],c.get('auth'),c.get('vector')) for c in st[:1]],'| det:',m.w(e['lab'].get('Detection','')))
