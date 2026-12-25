"""Regression cases from real records. Run: python3 test_engine.py. Every case where a plain reader said "not affected" wrongly is here."""
from engine import evaluate, naive
R = lambda v, p, vs, d='unaffected', **k: dict(aff=[dict(vendor=v, product=p, versions=vs, defaultStatus=d, **k)])
rg = lambda lo, hi, inc=False, ch=None: dict(version=lo, status='affected', **{'lessThanOrEqual' if inc else 'lessThan': hi}, **({'changes': [dict(at=c, status='unaffected') for c in ch]} if ch else {}))
rule = lambda v, p, s, b: dict(cve=[[v, p]], scheme=s, branch=b, like='zzz')
pan = rule('palo alto networks', 'pan-os', 'panos', 2); adc = rule('citrix', 'netscaler adc', 'netscaler', 2); vc = rule('vmware', 'vmware vcenter', 'vsphere', 2); fos = rule('fortinet', 'fortios', 'dotted', 2); gen = rule('x', 'p', 'dotted', 2)
P = R('Palo Alto Networks', 'PAN-OS', [rg('11.1.0', '11.1.16-h8', ch=['11.1.16-h8', '11.1.13-h19', '11.1.10-h39', '11.1.7-h15'])])
N = R('Citrix', 'NetScaler ADC', [rg('0', '14.1-73.64'), rg('0', '13.1-64.43'), rg('0', '13.1-37.296 FIPS and NDcPP')], 'affected')
CASES = [  # name, record, installed, rule, answer, answer of a plain reader or None
 ('CVE-2026-0342 PAN-OS, older hotfix of our maintenance release', P, '11.1.13-h5', pan, 'affected', 'not affected'),
 ('same, fixed hotfix', P, '11.1.13-h19', pan, 'not affected', 'not affected'),
 ('CVE-2026-141111 NetScaler 13.1 at its fix, inside the range of 14.1', N, '13.1-64.43', adc, 'not affected', 'affected'),
 ('same, one build before', N, '13.1-64.42', adc, 'affected', 'affected'),
 ('CVE-2026-149565 vCenter, update letters', R('VMware', 'VMware vCenter', [rg('8.0', '8.0 U3n')]), '8.0 U3m', vc, 'affected', 'not affected'),
 ('CVE-2026-144390 FortiOS, all versions of a branch', R('Fortinet', 'FortiOS', [rg('7.6.0', '7.6.8', True), rg('7.4.0', '7.4.*')]), '7.4.12', fos, 'affected', 'not affected'),
 ('CVE-2026-149133 FortiOS, our branch not named', R('Fortinet', 'FortiOS', [rg('8.0.0', '8.0.3', True)]), '7.4.12', fos, 'cannot tell', 'not affected'),
 ('CVE-2026-89048 Grafana, branch starts given as single versions', R('X', 'P', [dict(version='12.4.0', status='affected'), dict(version='13.0.0', status='affected')]), '12.2.1', gen, 'cannot tell', 'not affected'),
 ('CVE-2026-142748 .NET Framework, reversed range', R('X', 'P', [rg('3.5.0', '2.0.50727.9192')]), '3.5.1', gen, 'cannot tell', 'not affected'),
 ('N-central, the vendor changed from 26.x to 2026.x', R('X', 'P', [rg('0', '26.4.1')]), '2026.3.1.5', gen, 'cannot tell', 'not affected'),
 ('CVE-2026-145693 Exchange, no version stated', R('X', 'P', [dict(version='-', status='affected')], None), '15.2.1', gen, 'cannot tell', None),
]
bad = 0
for n, r, v, ru, want, plain in CASES:
    a = evaluate(r, dict(version=v), ru); q = naive(r, dict(version=v), ru); ok = a[0] == want and (plain is None or q == plain); bad += not ok
    print('ok  ' if ok else 'FAIL', n, '|', a[:3], '| plain reader:', q)
print(len(CASES), 'cases,', bad, 'failed')
