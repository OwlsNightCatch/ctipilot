import sys,time; sys.path[:0]=['tools','site']; import claim_ledger as cl, run_summary as rs, content_model as cm
t=time.time(); runs=cm.collect_runs(); E=cm.collect_entries()
f=[]
for r in runs:
    if str(r.get('started'))<sys.argv[1] or r.get('stood_down'): continue
    rid=r['run_id']; f.append((rid,sorted({e['id'] for e in E if e.get('run_id')==rid}|set(r.get('updated_entry_ids') or []))))
o=cl.unread_fixes(f)
oc={r['run_id']:rs.verification_outcome(r) for r in runs}
for k,v in o.items(): print(k,None if v is None else (len(v),len({c['entry'] for c in v})),oc[k])
for c in o.get(sys.argv[2]) or []: print('  ',c['entry'][:60],c['surface'],c['claim_id'],c['text'][:110])
print(time.time()-t)
