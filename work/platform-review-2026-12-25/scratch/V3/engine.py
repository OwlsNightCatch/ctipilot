"""The decision procedure of V3.md part D. Pure functions, no network. evaluate(record, component, rule) -> (answer, reason, detail, fixed).
mode 'naive' is the CVE schema algorithm with dotted numbers and defaultStatus, for comparison."""
import re
NUM = re.compile(r'^\d+(\.\d+)*$'); OPEN = {'', '*', '0', 'unspecified', 'n/a', '0.0.0'}
fold = lambda s: re.sub(r'\s+', ' ', (s or '').strip().lower())
def parse(scheme, s, edition=''):
    """version text -> comparable tuple, or None where this product's rule does not cover the form"""
    s = (s or '').strip()
    if re.match(r'^\d+(\.\d+)*\.\*$', s): return tuple(int(x) for x in s[:-2].split('.')) + (10**9,)   # "7.4.*" as an upper bound: the whole branch
    if scheme == 'panos':
        m = re.match(r'^(\d+)\.(\d+)\.(\d+)(?:-h(\d+))?$', s); return m and (int(m[1]), int(m[2]), int(m[3]), int(m[4] or 0))
    if scheme == 'netscaler':
        m = re.match(r'^(\d+)\.(\d+)-(\d+)\.(\d+)$', s); return m and tuple(int(x) for x in m.groups())
    if scheme == 'vsphere':
        m = re.match(r'^(\d+)\.(\d+)(?: U(\d+)([a-z]?))?$', s)
        if m and int(m[1]) <= 8: return (int(m[1]), int(m[2]), int(m[3] or 0), ord(m[4]) - 96 if m[4] else 0)
        m = re.match(r'^(\d+)\.(\d+)(?:\.(\d+|x))?(?:\.(\d+|x))?$', s); return m and tuple(0 if x in (None, 'x') else int(x) for x in m.groups())
    if scheme == 'esx':
        m = re.match(r'^ESXi(\d)(\d)U\d+[a-z]*-(\d+)$', s) or re.match(r'^ESXi-(\d+)\.(\d+)[\d.]*-(\d+)$', s)
        if m: return tuple(int(x) for x in m.groups())
        m = re.match(r'^(\d+)\.(\d+)(\.x)*$', s); return m and (int(m[1]), int(m[2]), 0)
    if scheme == 'milestone':
        m = re.match(r'^(\d+)\.(\d+)\.(\d+)(?:[-.](M|RC)(\d+))?$', s); return m and (int(m[1]), int(m[2]), int(m[3]), {None: 9, 'RC': 1, 'M': 0}[m[4]], int(m[5] or 0))
    return tuple(int(x) for x in s.split('.')) if NUM.match(s) else None
def pad(a, b): n = max(len(a), len(b)); return a + (0,) * (n - len(a)), b + (0,) * (n - len(b))
def lt(a, b): a, b = pad(a, b); return a < b
def le(a, b): a, b = pad(a, b); return a <= b
def names(rec, rule):
    """(confirmed rows, unconfirmed look-alikes)"""
    ok = {(fold(v), fold(p)) for v, p in rule['cve']}; hit = []; like = []
    for a in rec['aff']:
        k = (fold(a.get('vendor')), fold(a.get('product')))
        if k in ok: hit.append(a)
        elif k[0] == 'microsoft' and '.net framework' in k[1] and any(fold(x) in {q[1] for q in ok} for x in a.get('platforms') or []): hit.append(dict(a, bundled=k[1]))   # a part shipped with our product, e.g. .NET Framework on Windows Server
        elif re.search(rule['like'], k[1]) or re.search(rule['like'], k[0] + ' ' + k[1]): like.append(k)
    return hit, like
def one_row(a, v, rule, comp):
    """one affected[] row of the record against one installed version"""
    sc, depth = rule['scheme'], rule['branch']; d = a.get('defaultStatus', 'unknown'); vs = a.get('versions') or []
    if a.get('bundled'): return 'cannot tell', 'bundled-part', a['bundled'], None
    if sc == 'rpm':
        if d == 'unaffected' and not vs: return 'not affected', 'vendor-says-so', 'package %s' % a.get('packageName', '?'), None
        return 'cannot tell', 'package-needed', 'package %s' % a.get('packageName', '?'), None
    if any(e.get('version') == comp['version'] and not (e.get('lessThan') or e.get('lessThanOrEqual')) and e['status'] == 'affected' for e in vs): return 'affected', 'version-listed', comp['version'], None
    if sc == 'list': return 'cannot tell', 'list-without-ranges', '%d versions listed, ours is not one' % len(vs), None
    if v is None: return 'cannot tell', 'version-form', 'installed version not readable', None
    refuse = None; ranges = []
    for e in vs:
        hi = e.get('lessThan') or e.get('lessThanOrEqual'); inc = 'lessThanOrEqual' in e; lo = e.get('version') or ''
        if hi and re.search(r'FIPS|NDcPP', hi): continue                       # another edition, stated as such
        if not hi: refuse = refuse or ('single-versions', lo[:40]); continue   # a single version in a scheme that has ranges
        if hi == '*': H = None
        else:
            H = parse(sc, hi)
            if H is None: refuse = ('version-form', hi[:40]); continue
        L = (0,) if fold(lo) in OPEN else parse(sc, lo)
        if L is None and H and v and not (le(v, H) if inc else lt(v, H)): continue   # unreadable start, but the range ends below our version
        if L is None: refuse = ('version-form', lo[:40]); continue
        if H and L[0] and (L[0] > 1900) != (H[0] > 1900): refuse = ('scheme-changed', '%s to %s' % (lo, hi)); continue
        if H and not lt(L, H) and not (inc and le(L, H)): refuse = ('range-broken', '%s to %s' % (lo, hi)); continue
        ranges.append((L, H, inc, e['status'], e.get('changes') or [], hi, lo))
    if any(H and v[0] and H[0] and (v[0] > 1900) != (H[0] > 1900) for _, H, *_ in ranges): return 'cannot tell', 'scheme-changed', ranges[0][5], None
    inside = lambda r: le(r[0], v) and (r[1] is None or (le(v, r[1]) if r[2] else lt(v, r[1])))
    br = lambda t: t[:depth]
    aff = [r for r in ranges if r[3] == 'affected']; una = [r for r in ranges if r[3] == 'unaffected']
    own = [r for r in aff if r[1] and br(r[1]) == br(v)] if depth else aff
    if own:                                                                    # the vendor states a fix for our branch: only that range counts
        r = max(own, key=lambda r: pad(r[1], (0,) * 6)[0]); ch = [(parse(sc, c['at']), c['status']) for c in r[4]]
        if any(c[0] is None for c in ch): return 'cannot tell', 'version-form', 'changes', None
        if sc == 'panos' and any(c[1] == 'unaffected' and c[0][:3] == v[:3] and v[3] >= c[0][3] for c in ch): return 'not affected', 'fixed-in-branch', 'hotfix of our maintenance release', r[5]
        if inside(r) or any(inside(x) for x in own):
            if refuse and refuse[0] == 'range-broken': pass
            if r[1][-1] == 10**9: return 'affected', 'no-fix-in-branch', 'all versions of %s' % r[5], None
            return 'affected', 'in-range', '%s to %s%s' % (r[6], '' if r[2] else 'before ', r[5]), ('after ' if r[2] else '') + r[5]
        if refuse: return ('cannot tell',) + refuse + (None,)
        if lt(v, r[0]): return 'cannot tell', 'below-range', 'range starts at %s' % r[6], None
        return 'not affected', 'fixed-in-branch', '%s %s %s' % (comp['version'], '>' if r[2] else '>=', r[5]), r[5]
    hit = [r for r in aff if inside(r)]                                        # inside a clean affected range decides, whatever else is unreadable
    if hit: return 'affected', 'no-fix-in-branch' if hit[0][1] else 'open-range', '%s to %s' % (hit[0][6], hit[0][5]), (('after ' if hit[0][2] else '') + hit[0][5]) if hit[0][1] else None
    if refuse: return ('cannot tell',) + refuse + (None,)
    if any(inside(r) for r in una): return 'not affected', 'vendor-range', 'inside a range stated as unaffected', None
    return 'cannot tell', 'branch-not-listed', 'stated: ' + ', '.join(r[5] for r in aff)[:80], None
def evaluate(rec, comp, rule):
    hit, like = names(rec, rule)
    if not hit: return ('cannot tell', 'name-unconfirmed', like[0][1], None) if like else None
    ver = comp.get('version')
    if ver == 'automatic': return 'cannot tell', 'updates-itself', 'one check of the update channel, not one per CVE', None
    if not ver: return 'cannot tell', 'version-missing', '', None
    rs = [one_row(a, parse(rule['scheme'], ver), rule, comp) for a in hit]
    for want in ('affected', 'cannot tell', 'not affected'):
        for r in rs:
            if r[0] == want: return r
def naive(rec, comp, rule):
    """what a plain CVE-schema reader answers: dotted numbers, letters cut off, defaultStatus trusted"""
    hit, _ = names(rec, rule)
    if not hit: return None
    n = lambda s: tuple(int(x) for x in re.findall(r'\d+', s or '')) or (0,)
    v = n(comp['version']); out = []
    for a in hit:
        s = a.get('defaultStatus', 'unaffected')
        for e in a.get('versions') or []:
            hi = e.get('lessThan') or e.get('lessThanOrEqual')
            if hi and le(n(e['version']), v) and (hi == '*' or (le(v, n(hi)) if 'lessThanOrEqual' in e else lt(v, n(hi)))):
                s = e['status']
                for c in sorted(e.get('changes') or [], key=lambda c: n(c['at'])):
                    if le(n(c['at']), v): s = c['status']
                break
            if not hi and n(e['version']) == v: s = e['status']; break
        out.append(s)
    return 'affected' if 'affected' in out else 'cannot tell' if 'unknown' in out else 'not affected'
