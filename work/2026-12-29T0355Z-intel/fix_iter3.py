import pathlib
D = pathlib.Path('entries/2026-12-29')
def sub(pat, reps):
    p = next(D.glob(pat)); t = p.read_text()
    for old, new in reps:
        if t.count(old) != 1:
            print('FAIL', p.name, t.count(old), old[:90]); continue
        t = t.replace(old, new)
    p.write_text(t)
sub('citrix-*.md', [
 ('Attackers exploited CVE-2026-90436 to copy customer data', 'An attacker exploited CVE-2026-90436 to copy customer data'),
 ('web and proxy logs for requests carrying a SOAP Fault, and shells', 'logs that keep request bodies (WAF or proxy body logging) for requests carrying a SOAP Fault, and shells'),
 ('Look for inbound requests carrying a SOAP Fault element ([CISA KEV', 'Look for inbound requests carrying a SOAP Fault element, which only logs that keep request bodies show ([CISA KEV'),
])
sub('ansible-*.md', [
 ("compare collection archive SHA-256 checksums with those recorded at approval or, failing that, the publisher's git tag or release; where an unexplained difference ran, treat",
  "compare collection archive SHA-256 checksums with those recorded at approval, or without one, compare the installed files with the publisher's git tag or release; where a collection with an unexplained difference ran, treat"),
])
sub('cve-2026-160819-*.md', [
 ('18.4.3 or 18.10.0 and later fix all 13 advisories', '18.4.3 or 18.10.0 and later (on 18.5 to 18.9, from 18.7.0) fix all 13 advisories'),
])
sub('unit-42-*.md', [
 ('T1685, T1505.003, T1105]', 'T1685, T1505.003, T1105, T1496.001]'),
])
