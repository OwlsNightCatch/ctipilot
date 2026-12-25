"""What reaches a person. usage: reach.py <rows.json>"""
import json, sys, collections as C
R = json.load(open(sys.argv[1])); N = 30
open_ = [r for r in R if r['ans'] != 'not affected']; days = lambda S: len({r['day'] for r in S})
def show(name, S):
    cv = {r['cve'] for r in S}; it = {(r['prod'], r['day']) for r in S}; cov = {r['cve'] for r in S if r['entry']}
    print('%-64s rows %4d  CVEs %4d  a day %5.1f | product-and-day items %3d, a day %.1f | CVEs in an entry %d' % (name, len(S), len(cv), len(cv)/N, len(it), len(it)/N, len(cov)))
print('rows', len(R), 'CVEs', len({r['cve'] for r in R}), dict(C.Counter(r['ans'] for r in R)))
show('all rows of the estate (a plain subscription)', R); show('not affected removed', open_)
man = [r for r in open_ if r['why'] != 'updates-itself']; show('and self-updating products folded', man)
cr = [r for r in man if r['cvss'] >= 9]; show('  of these CVSS 9.0 or more', cr)
b3 = [r for r in man if r['bod'].startswith('3d')]; show('  CISA table: 3 days', b3); show('  CISA table: 3 or 14 days', [r for r in man if r['bod'][:2] in ('3d', '14')])
ex = [r for r in man if r['exploited']]; show('  exploited', ex)
ruleA = [r for r in man if r['exploited'] or (r['exp'] == 'Y' and r['auto'] and r['total'])]; show('RULE: exploited, or exposed + automatable + total control', ruleA)
nofix = [r for r in man if r['exp'] == 'Y' and not r['fix'] and not r['exploited']]; show('  exposed and no fix known to the record', nofix)
auto = [r for r in R if r['why'] == 'updates-itself' and r['exploited']]; show('self-updating and exploited (check the update arrived)', auto)
print('SSVC missing in the rule set, read from the vector:', sum(r['src'] == 'vector' for r in ruleA), 'of', len(ruleA))
print('update tasks: product and fixed level'); g = C.defaultdict(list)
for r in man: g[(r['prod'], r['fix'] if r['ans'] == 'affected' else r['ans'] + ': ' + r['why'])].append(r)
print(len(g), 'tasks'); [print('  %-28s %-46s %4d CVEs, %d exploited, %d in the rule' % (k[0], str(k[1])[:46], len(v), sum(x['exploited'] for x in v), sum(x in ruleA for x in v))) for k, v in sorted(g.items(), key=lambda x: -len(x[1]))[:45]]
print('RULE rows not covered by an entry:'); [print('  ', r['cve'], r['prod'], r['ans'], r['why'], r['bod'], r['day'], 'expl' if r['exploited'] else '', r['title'][:80]) for r in ruleA if not r['entry']]
print('RULE rows covered:'); [print('  ', r['cve'], r['prod'], r['ans'], r['why'], r['bod'], r['day'], 'expl' if r['exploited'] else '', r['entry'][0]) for r in ruleA if r['entry']]
