import sys,cProfile,pstats; sys.path[:0]=['tools','site']; import claim_ledger as cl
w=cl.ROOT/'work/2026-12-20T1406Z-audit'; ids=cl._load_ids(w/'truth-TA.ledger.yaml')
p=cProfile.Profile(); p.enable(); H=cl.readings(before=w.name,ids=ids); p.disable()
print(len(H)); pstats.Stats(p).sort_stats('cumtime').print_stats(14)
