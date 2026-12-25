import sys; sys.path.insert(0,'tools')
import retro,collections,json
rows=retro.suggestions(since='2026-11-27')
C=collections.Counter
print(len(rows), rows[0].keys())
print(C((r['decision'] or {}).get('status','open') for r in rows))
print(C(r.get('target','').split(' ')[0].split(',')[0] for r in rows).most_common(15))
print(C(r.get('area') for r in rows).most_common())
for r in rows:
    if (r['decision'] or {}).get('status')in('rejected',):
        print(f"- {r['retro'][:15]}#{r['id']} [{r.get('area')}] {r.get('target','')[:50]} :: P: {' '.join(str(r.get('proposal')).split())[:230]} || WHY: {' '.join(str(r['decision'].get('note')).split())[:230]}")
