import pathlib
D = pathlib.Path('entries/2026-12-29')
def sub(path, reps):
    p = pathlib.Path(path)
    t = p.read_text()
    for old, new in reps:
        if t.count(old) != 1:
            print('FAIL', p.name, t.count(old), old[:90]); continue
        t = t.replace(old, new)
    p.write_text(t)
def g(pat):
    return str(next(D.glob(pat)))
SS = "[StepSecurity, 2026-12-28](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)"
CA = "[Cacti, 2026-12-27](https://github.com/Cacti/cacti/security/advisories/GHSA-qpc4-4j9q-wc9g)"
FE = "[Field Effect, 2026-12-28](https://fieldeffect.com/blog/two-unpatched-cacti-vulnerabilities-require-mitigation)"
WZ = "[WZ-IT, 2026-12-18](https://wz-it.com/en/blog/xwiki-vulnerabilities-december-2026-unauthenticated-rce/)"

sub(g('cve-2026-160357-*.md'), [
 ('record paths and hashes of unexpected JSP and class files in the gateway web root.', 'record paths and hashes of unexpected JSP files in the gateway web root and of the Java and class files generated from them.'),
 ('The advisory names no fixed version, and disabling the query API affects applications that use the HCP Search API.', 'The advisory names no fixed version and recommends disabling the metadata query API on every node, which affects applications that use the HCP Search API.'),
])
sub(g('unit-42-*.md'), [
 ('techniques: [T1190, T1219, T1036, T1053.005, T1547.001, T1685, T1505.003, T1105]', 'techniques: [T1190, T1219, T1036, T1059.001, T1053.005, T1543.003, T1547.001, T1685, T1505.003, T1105]'),
 ('whose upload form did not validate file types and ran them as SYSTEM', 'whose upload form did not validate file types and ran uploaded scripts as SYSTEM'),
 ('They then deleted the web shells while the service kept running', "They then ran AnyDesk's uninstall command (`--remove`) and deleted the web shells, yet the service kept running"),
 ('- A ScreenConnect client command line naming a relay', '- AnyDesk still running as a service after its uninstall command (`--remove`) was run.\n- A ScreenConnect client command line naming a relay'),
])
sub(g('ew-berikon-*.md'), [
 ('  The Berikon (Aargau) electricity utility says a targeted attack on an external IT service provider took customer\n  and contact data. Power supply was never at risk.',
  '  The commune of Berikon (Aargau) says a targeted attack on an external IT service provider of its electricity utility\n  took customer and contact data. Power supply was never at risk.'),
])
sub('entities/registry.yaml', [
 ('took customer and contact data; power supply was never at risk (EW Berikon, December 2026).', 'took customer and contact data; power supply was never at risk (Gemeinde Berikon, December 2026).'),
 ('Remote access trojan and cryptocurrency miner manager delivered', 'Remote access trojan, credential stealer and cryptocurrency miner manager delivered'),
 ('launches the Digger RAT and miner manager (Unit 42, 2026-12-28).', 'launches Digger, a RAT that manages miners and steals credentials (Unit 42, 2026-12-28).'),
])
sub(g('ansible-*.md'), [
 ('through a zero-day and the registry is offline.', 'through a zero-day, and the registry is offline as of 28 December.'),
 ("\"List Ansible collections and roles pulled from Galaxy since 7 December, directly or through a mirror or cache, and compare archive SHA-256 checksums with those recorded at approval, or where none was recorded with the publisher's git tag or release; where a collection with an unexplained difference ran, treat the hosts as potentially compromised and rotate the credentials the automation could reach.\"",
  "\"List Ansible collections and roles pulled from Galaxy since 7 December, mirrors and caches included. Check each role came from the repository you expect, and compare collection archive SHA-256 checksums with those recorded at approval or, failing that, the publisher's git tag or release; where an unexplained difference ran, treat those hosts as potentially compromised and rotate the credentials the automation could reach.\""),
 ('review imports since 7 December and rotate import-worker credentials.', 'review imports since 7 December for collections with doc fragments or filter plugins, and rotate import-worker credentials.'),
 ('**Detection:** proxy, CI and process network logs since 7 December show Galaxy downloads as two connections from the `ansible-galaxy` process (shown as `python3`), one to `galaxy.ansible.com` for the API and one to `ansible-galaxy-ng.s3.dualstack.us-east-1.amazonaws.com` for the archive',
  '**Detection:** proxy logs since 7 December show Galaxy downloads as connections to `galaxy.ansible.com` for the API and `ansible-galaxy-ng.s3.dualstack.us-east-1.amazonaws.com` for the archive; a CI network monitor shows both from the `ansible-galaxy` process (shown as `python3`)'),
 (f'**Defender takeaway:** community content on Galaxy is unsigned, so signature checks do not help here ({SS}).',
  f'**Defender takeaway:** community content on Galaxy is unsigned, so signature checks do not help. Keep CI and repository caches that synced from Galaxy without purging or re-syncing them, and do not re-download from Galaxy until Red Hat says which versions, if any, were affected ({SS}).'),
])
sub(g('cacti-*.md'), [
 ('title: "Cacti 1.2.0 to 1.2.31 behind nginx with PHP-FPM:', 'title: "Cacti 1.2.0 to 1.2.31 behind nginx with PHP-FPM and no file check:'),
 (f'and researchers report that the application log does not record account creation, so where the pattern shows, treat SNMP community strings as exposed and rotate them ({FE}).',
  f'and the bypass also reads device SNMP community strings without creating any account, so where the pattern shows, rotate them ({CA}, {FE}).'),
])
sub(g('sogo-in-mailcow-*.md'), [
 ('Update to 2026-12b now, or set\n    SKIP_SOGO=y until you can.', 'Update to 2026-12b now, or set\n    SKIP_SOGO=y and run docker compose up -d until you can.'),
])
sub(g('cve-2026-160819-*.md'), [
 (f'**Defender takeaway:** aim above the minimum. Move off 16.10, which has no fix for four of the December flaws; 17.10.11, 18.4.3 or 18.10.0 and later fix all 13 advisories of 15 to 17 December, three of them guest code execution, and current releases list further fixes still under embargo ({WZ}).',
  f'**Defender takeaway:** move off 16.10: four flaws published in 2026 have no fix there. Releases 17.10.11, 18.4.3 or 18.10.0 and later fix all 13 advisories of 15 to 17 December, of which 16.10.18 covers 12, and as of 17 December current releases listed further embargoed fixes ({WZ}).'),
])
