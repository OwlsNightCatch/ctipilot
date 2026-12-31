p = "/home/user/ctipilot/work/2026-12-31T0355Z-intel/S1.build.py"
s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:60], s.count(a))
    s = s.replace(a, b)

rep('cl("option not on by default; a login request then grants remote root"',
    'cl("section for releases before 2.680: option off by default; with it on, a login request grants remote root"')
rep('src(OMADA, "TP-Link (security advisory 5454)", "2026-12-29", "primary")',
    'src(OMADA, "TP-Link (security advisory 5454, undated page)", None, "primary")')
rep('"The advisory states no exploitation and no workaround and does not say whether the cluster service listens outside cluster mode; restrict network access to the controller meanwhile (T1190)."',
    '"The advisory does not mention exploitation, describes no workaround and does not say whether the cluster service listens outside cluster mode (T1190)."')
rep('"BSI\'s summary for the same release batch describes the attacker as authenticated, which conflicts with the vendor\'s description of this flaw. No exploitation is reported."',
    '"BSI\'s summary for the same release batch describes the attacker as authenticated, which conflicts with the vendor\'s description of this flaw. The vendor advisory does not mention exploitation."')
rep('"No exploitation is reported; the earlier Livewire flaw CVE-2025-54068 has been in CISA KEV since 2026-03-20."',
    '"The advisory does not mention exploitation; the earlier Livewire flaw CVE-2025-54068 has been in CISA KEV since 2026-03-20."')
rep('"CISA\'s decision tree records no exploitation; CNA CVSS 4.0 is 9.2 with high attack complexity. The advisory does not say whether',
    '"Neither advisory mentions exploitation; the CVSS 4.0 score is 9.2 with high attack complexity (CCB). The advisory does not say whether')
rep('cl("CCB: outsiders can gain administrator rights through survey pages", "claim", "CCB Belgium", RC_CCB, "Outsiders can gain administrator rights through survey pages."),',
    'cl("CCB: outsiders can gain administrator rights through survey pages", "claim", "CCB Belgium", RC_CCB, "Outsiders can gain administrator rights through survey pages."),\n        cl("CVSS 4.0 9.2 for CVE-2026-113588", "fact", "CCB Belgium", RC_CCB, "CVE-2026-113588: 9.2"),')
rep('"no", "no (CISA SSVC none)", "before 17.5.1"', '"no", "not mentioned", "before 17.5.1"')
open(p, "w", encoding="utf-8").write(s)
