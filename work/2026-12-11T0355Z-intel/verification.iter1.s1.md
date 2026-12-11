**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-11T05:12:30Z · ended_at=2026-12-11T05:19:57Z · duration_seconds=447

## Verification report: 2026-12-11T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#2 · 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693 · claim 32c0589089 · "([Microsoft Exchange Team Blog, 2026-12-10](https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442)) and sources[] date: "2026-12-10""
  The Exchange Team post was published 2026-12-08 (byline 'Dec 08, 2026', page data datePublished '12/8/2026', postTime 2026-12-08T10:03:45-08:00) and revised on 2026-12-09 and 2026-12-10 (its own 'Updates to this blog post' list). A revised-in-place page keeps its publication date as the label: label and sources[].date should read 2026-12-08, with 'updated on 2026-12-10' staying in the prose (it already names the revision).
  class: date

### F4 Unsupported / hallucinated facts

#1 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 7de4b81fa4 · "cves[CVE-2026-125958].affected: 'neither names a fixed build (CVSS 4.0 7.5 per both)'"
  Rapid7's post (https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/, modified 2026-12-07) says 'the vendor released N-central 2026.4 Hotfix 5 (version 2026.4.1.57), which remediates CVE-2026-125958. All versions of N-central prior to 2026.4.1.57 are vulnerable.' So one of the two named records does name a fixed build, and the same record's `fixed` field now says Hotfix 5. Drop 'neither names a fixed build' (the N-able CNA record EUVD-2026-122957 gives only 'through 24.6.1') and, since Rapid7 and RavenAI carry it, name build 2026.4.1.57 in `fixed`.
  class: fix

### F9 Surface contradiction

#3 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · "main analysis: 'against the 678,000 the ministry has established' vs section 2026-12-11: 'states that fiscal and cadastral data of more than one million individuals and professionals were stolen'"
  The newest section carries the CNIL's count of more than one million (Silicon.fr breaks it down as 352,926 + 251,143 e-contacts and 430,975 + 1,079 SPDC), but the unchanged main analysis still presents 678,000 as the established total ('the gap between them is worth holding onto', comparing the actor's 2 million claim with the ministry's figure). A superseded count read against the newest section: date the main-analysis figure ('as of the ministry's 2026-08-14 statement') or point to the update, so the two do not read as one state.
  class: count

#4 · 2026-08-15/france-dgfip-tax-authority-credential-intrusion · claim 4dd81fbaa2 · "DGFiP learning of the attack from the attacker's own claim on 2026-08-13"
  (low confidence) Silicon.fr says both 'La DGFIP n'a découvert l'attaque que par la revendication de l'attaquant, le 13 août' and, further down, that logs were analysed only on 12 August 'le jour où l'ANSSI l'a informée de la mise en vente de données fiscales'; the ministry's statement dates the claims to 'Mercredi 12 et jeudi 13 août' and its investigations to 'depuis le 12 août', and the entry's own main analysis and summary say the dataset was advertised and investigations opened on 2026-08-12. The section relays the 13 August date without noting the 12 August dates; attribute it ('per Silicon.fr') and state the 12 August notice, or drop the date.
  class: date

#5 · 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693 · claim e3186da43f · "adds an FAQ saying that if you install CU1 you must then install the December 2026 security update ... Installing the December updates therefore does not replace the emergency mitigation."
  (low confidence) The MSRC FAQ answers 'will the Exchange Server be protected from this vulnerability? No, if you install the Exchange SE CU1, you must then install the December 2026 security update', which reads as if the December update contributes to protection, while the Exchange Team post says 'No, the permanent fix for CVE-2026-145693 is not yet available'. The section relays both and resolves the tension only by the uncited 'therefore'. Say in one clause what Microsoft's FAQ does and does not claim for the December update (it does not say the update fixes the flaw), or confine the FAQ sentence to the CU1 installation order.
  class: fix

### F10 Missed angles

#7 · run-record · "Contradictions carried: FortiWeb CVE-2026-142383: NCSC-CH advisory 13337 says exploited according to Fortinet, Fortinet FG-IR-26-280 says Known Exploited: No; the earlier drop stands."
  NCSC-CH (the home-region national CERT) published advisory 13337 on 2026-12-10 (https://security-hub.ncsc.admin.ch/#/posts/13337): FortiWeb 'Unauthenticated Admin Authentication Bypass', CVSS 9.8, 'Exploited according to Fortinet, not yet in KEV catalog', no workaround, affected builds start at the fixed builds of the exploited CVE-2025-64446; Fortinet FG-IR-26-280 (2026-12-09) lists the same flaw as unauthenticated, 'Known Exploited: No'. A pre-auth full-admin bypass on an internet-facing WAF with a national CERT stating exploitation is a candidate for a vulnerability entry that carries the conflict between the two statements (the 2026-12-10 drop's reopen condition was a PSIRT or KEV statement, and a PSIRT statement now exists); the run record carries it only as a note. Suggested search: 'FortiWeb CVE-2026-142383 FG-IR-26-280 exploited'.

### F18 Action-item discipline

#6 · 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline · claim 84de636d9c · "check the web logs for POST requests to the Axis endpoint /dms/services/ServerUI carrying a SOAP fault and the host for a symlink at the N-central flag file path, treating a hit as a full compromise, because public proof-of-concept code exists for all 17 CVE ids of Hotfix 3 and, per N-able, for the eight of Hotfix 5, Hotfix 2 did not stop 4EverAble2Shell ..."
  The single action bundles the Defender takeaway (upgrade to Hotfix 5, Agents and Probes to 2026.4.1.40, Legacy API check) with the body's **Detection:** hunt for 4EverAble2Shell ('POST requests to the Axis endpoint /dms/services/ServerUI, a symlink at the N-central flag file path') and a 60-word rationale; the hunt and rationale restate the body. Keep the start-now task (upgrade the server to Hotfix 5, confirm the Legacy API is off and unreachable) and leave the hunt and the 'because' clause to the body.
  class: actions

### Verdict

NEEDS_FIXES (truth: 2, editorial: 3, advisory: 2)

Coverage: one missed angle (F10): FortiWeb CVE-2026-142383, NCSC-CH 13337 vs Fortinet FG-IR-26-280; run record notes checked for truth (counts, times, KEV window, entry list, sweep size) and hold
Claims: 50 in scope, 50 with a verdict row (F18 1, F3 1, F4 1, ok 47)

### Findings summary (machine-readable)

```yaml
- code: F4
  category: hallucinated-fact
  class: fix
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: 7de4b81fa4
  url_or_quote: "cves[CVE-2026-125958].affected: 'neither names a fixed build (CVSS 4.0 7.5 per both)'"
  summary: "Rapid7's post (https://www.rapid7.com/blog/post/ve-cve-2026-125958-n-able-n-central-privilege-escalation-via-unsigned-upgrade-packages/, modified 2026-12-07) says 'the vendor released N-central 2026.4 Hotfix 5 (version 2026.4.1.57), which remediates CVE-2026-125958. All versions of N-central prior to 2026.4.1.57 are vulnerable.' So one of the two named records does name a fixed build, and the same record's `fixed` field now says Hotfix 5. Drop 'neither names a fixed build' (the N-able CNA record EUVD-2026-122957 gives only 'through 24.6.1') and, since Rapid7 and RavenAI carry it, name build 2026.4.1.57 in `fixed`."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693
  claim_id: 32c0589089
  url_or_quote: "([Microsoft Exchange Team Blog, 2026-12-10](https://techcommunity.microsoft.com/blog/exchange/released-december-2026-exchange-server-security-updates/4579442)) and sources[] date: \"2026-12-10\""
  summary: "The Exchange Team post was published 2026-12-08 (byline 'Dec 08, 2026', page data datePublished '12/8/2026', postTime 2026-12-08T10:03:45-08:00) and revised on 2026-12-09 and 2026-12-10 (its own 'Updates to this blog post' list). A revised-in-place page keeps its publication date as the label: label and sources[].date should read 2026-12-08, with 'updated on 2026-12-10' staying in the prose (it already names the revision)."
- code: F9
  category: surface-contradiction
  class: count
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  url_or_quote: "main analysis: 'against the 678,000 the ministry has established' vs section 2026-12-11: 'states that fiscal and cadastral data of more than one million individuals and professionals were stolen'"
  summary: "The newest section carries the CNIL's count of more than one million (Silicon.fr breaks it down as 352,926 + 251,143 e-contacts and 430,975 + 1,079 SPDC), but the unchanged main analysis still presents 678,000 as the established total ('the gap between them is worth holding onto', comparing the actor's 2 million claim with the ministry's figure). A superseded count read against the newest section: date the main-analysis figure ('as of the ministry's 2026-08-14 statement') or point to the update, so the two do not read as one state."
- code: F9
  category: surface-contradiction
  class: date
  entry: 2026-08-15/france-dgfip-tax-authority-credential-intrusion
  claim_id: 4dd81fbaa2
  url_or_quote: "DGFiP learning of the attack from the attacker's own claim on 2026-08-13"
  summary: "(low confidence) Silicon.fr says both 'La DGFIP n'a découvert l'attaque que par la revendication de l'attaquant, le 13 août' and, further down, that logs were analysed only on 12 August 'le jour où l'ANSSI l'a informée de la mise en vente de données fiscales'; the ministry's statement dates the claims to 'Mercredi 12 et jeudi 13 août' and its investigations to 'depuis le 12 août', and the entry's own main analysis and summary say the dataset was advertised and investigations opened on 2026-08-12. The section relays the 13 August date without noting the 12 August dates; attribute it ('per Silicon.fr') and state the 12 August notice, or drop the date."
- code: F9
  category: surface-contradiction
  class: fix
  entry: 2026-12-07/exchange-server-se-owa-cross-site-scripting-cve-2026-145693
  claim_id: e3186da43f
  url_or_quote: "adds an FAQ saying that if you install CU1 you must then install the December 2026 security update ... Installing the December updates therefore does not replace the emergency mitigation."
  summary: "(low confidence) The MSRC FAQ answers 'will the Exchange Server be protected from this vulnerability? No, if you install the Exchange SE CU1, you must then install the December 2026 security update', which reads as if the December update contributes to protection, while the Exchange Team post says 'No, the permanent fix for CVE-2026-145693 is not yet available'. The section relays both and resolves the tension only by the uncited 'therefore'. Say in one clause what Microsoft's FAQ does and does not claim for the December update (it does not say the update fixes the flaw), or confine the FAQ sentence to the CU1 installation order."
- code: F18
  category: action-item-discipline
  class: actions
  entry: 2026-11-10/n-able-n-central-33-unpatched-flaws-public-pocs-offline
  claim_id: 84de636d9c
  url_or_quote: "check the web logs for POST requests to the Axis endpoint /dms/services/ServerUI carrying a SOAP fault and the host for a symlink at the N-central flag file path, treating a hit as a full compromise, because public proof-of-concept code exists for all 17 CVE ids of Hotfix 3 and, per N-able, for the eight of Hotfix 5, Hotfix 2 did not stop 4EverAble2Shell ..."
  summary: "The single action bundles the Defender takeaway (upgrade to Hotfix 5, Agents and Probes to 2026.4.1.40, Legacy API check) with the body's **Detection:** hunt for 4EverAble2Shell ('POST requests to the Axis endpoint /dms/services/ServerUI, a symlink at the N-central flag file path') and a 60-word rationale; the hunt and rationale restate the body. Keep the start-now task (upgrade the server to Hotfix 5, confirm the Legacy API is off and unreachable) and leave the hunt and the 'because' clause to the body."
- code: F10
  category: missed-angle
  entry: run-record
  url_or_quote: "Contradictions carried: FortiWeb CVE-2026-142383: NCSC-CH advisory 13337 says exploited according to Fortinet, Fortinet FG-IR-26-280 says Known Exploited: No; the earlier drop stands."
  summary: "NCSC-CH (the home-region national CERT) published advisory 13337 on 2026-12-10 (https://security-hub.ncsc.admin.ch/#/posts/13337): FortiWeb 'Unauthenticated Admin Authentication Bypass', CVSS 9.8, 'Exploited according to Fortinet, not yet in KEV catalog', no workaround, affected builds start at the fixed builds of the exploited CVE-2025-64446; Fortinet FG-IR-26-280 (2026-12-09) lists the same flaw as unauthenticated, 'Known Exploited: No'. A pre-auth full-admin bypass on an internet-facing WAF with a national CERT stating exploitation is a candidate for a vulnerability entry that carries the conflict between the two statements (the 2026-12-10 drop's reopen condition was a PSIRT or KEV statement, and a PSIRT statement now exists); the run record carries it only as a note. Suggested search: 'FortiWeb CVE-2026-142383 FG-IR-26-280 exploited'."
```

## Retro

The scope's passages for the actions[0] and cves[CVE-2026-125958] rows pointed at pages that do not carry the clause (remediation page, Huntress); the Rapid7 page that contradicts the affected text was not in the row's pages, so it took a grep of the entry's other cached bodies to find it.
A per-claim 'pub date' hint (JSON-LD datePublished or byline) in the pages block would have exposed the Exchange Team post's Dec 08 publication date without opening the raw HTML.
none further
