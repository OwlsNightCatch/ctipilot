**Model:** Sonnet 5.6 (`claude-sonnet-5-6`)
**Timestamps:** started_at=2026-12-31T05:42:57Z · ended_at=2026-12-31T05:50:00Z · duration_seconds=423

## Verification report: 2026-12-31T0355Z-intel (iter2.s3, role post-fix)

### Deltas

- #26 (94182 sourcing note / multi-source): confirmed fixed, fields declared.
- #27 (94182 credibility): confirmed fixed (3 to 2, declared); reliability B remains, see the F17 finding.
- #28 (94182 record summary and section wording): confirmed fixed.
- #29 (94182 'since 30 December'): confirmed fixed, reads as listing date.
- #30 (Samba bookworm covers both CVEs): confirmed in Exposure, section, summary and cves[]; the trixie citation for CVE-2026-125632 is not carried by its page (new F3).
- #100 (GeoServer Previdian date label): confirmed fixed (2026-12-08, state named 'As of 31 December').
- #101 (could let): confirmed fixed.
- #102 (headline native GDAL): confirmed fixed.
- #103 (default-config tag): confirmed removed.
- #104 (credibility 2, single-source): confirmed fixed.
- #105 (Detection sign): request-body sign confirmed against the advisory; the 'file reads' half of the host bullet still names no usable sign (F11).
- #106 (PoC / Nuclei template): body clause added; cves[] status and tags still omit poc-public (F8).
- #107 (wording, evidence quote): confirmed fixed.
- #151 (targeted entry fixed field): confirmed fixed there; the sibling 94182 record still drops the same condition (F3).
- #152 (card-number script review): confirmed against Lupovis.
- #153 (XML-RPC Detection bullet): content confirmed against Lupovis; its placement moved the first three bullets under the Lupovis citation (new F3).
- #154 (device sign detail): confirmed applied in the Detection list; the change line needed no change.
- #155 (record summary adds items): applied, but drops the 'cannot move to 26' condition (F3).
- #156 ('Since 30 December', T1496): confirmed fixed.
- #160 (older-phone releases, 18.0 floor, bucket hostnames): confirmed against iVerify.
- #161 (kit customers, not only DeadTag): confirmed, the section says 'the kit's customers'.
- #162 (record summary, T1102.001/T1027.003): confirmed; summary grammar garbled (F11).

### F3 Citation does not support the claim

#1 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim 839d0fbfe9, 59b4554910, 05783ec55c · "- Requests: an XML-RPC `print-provider.registerPrinter4` call ... ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s))"
  The new Lupovis bullet was inserted between the first three Detection bullets and the PaperCut citation on 'Application logs' that covered them, so their first following citation is now Lupovis. That page carries none of them: no 'Development/Beta', device-limit, lib-ext, server.log, Site Server, scan action or outbound-connection wording. PaperCut's 29 December bulletin carries all of it ('Unexpected plug-ins in [install dir]/server/lib-ext/', 'shown as "Development/Beta Generic Device"'). Fix: move the Requests bullet below 'Application logs', or end each of the first three bullets (or the third) with the PaperCut 29 December citation.

#2 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · claim 629b13fd18 · "cves[CVE-2026-94182] fixed: "26.0.7; 25.0.14; no 24.x fix planned""
  Dropped condition, the same defect fixed this iteration on the sibling entry only. The 10 December bulletin says 'Fixed in: PaperCut NG/MF 26.0.7 ...; 25.0.14 ... The Release Station configuration changes in Steps to resolve are also required.' A 26.0.7 server with default settings reads as fixed in this record. Fix: '26.0.7; 25.0.14, plus the 10 December Release Station settings; no 24.x fix planned'.
  class: fix

#3 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim 74836c3822 · "record 2026-12-31T04:33:35Z summary: "PaperCut's revisions add an unverified device sign and let version 24 sites use 25.0.15""
  Drops the condition that the section and the bulletin keep: 'Upgrade to 26.0.8. If something prevents you moving to version 26, 25.0.15 also contains the fixes in this bulletin.' The summary reads as an equal choice for version 24 sites. Fix: 'let version 24 sites that cannot move to 26 use 25.0.15'.
  class: fix

#4 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim 94631a5c03, 042d129af7, 1b7bcb38e4 · "Debian ships fixes for this flaw and CVE-2026-135113: ... trixie 2:4.22.11+dfsg-0+deb13u3 ([Debian, 2026-12-31](https://security-tracker.debian.org/tracker/CVE-2026-135113))"
  The trixie fix for CVE-2026-125632 ('this flaw') is cited to the CVE-2026-135113 tracker page, which never names CVE-2026-125632; the DLA page covers bookworm only, and no other cited page ties trixie deb13u3 to 125632. The fact is true: https://security-tracker.debian.org/tracker/CVE-2026-125632 (read this iteration) lists 'trixie (security) | 2:4.22.11+dfsg-0+deb13u3 | fixed' (DSA-6719-1). This fire removed that page from sources. Fix: restore it to sources[] and cite it beside the 135113 page in Exposure and in the 31 December section.

### F8 Needs more research

#7 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · "cves[CVE-2026-120706] status: [patch-available]"
  The cited Previdian page says 'Public proof-of-concept code is available' and its timeline records 'Public PoC available' besides the 23 December Nuclei template, which the body already reports, yet the cves[] status and tags carry no poc-public. A triage view reading the status sees no public exploit for an internet-facing geo server. Fix: add poc-public to cves[].status and tags (Previdian calls the other PoCs unverified).
  class: exploitation

### F11 Editorial / less-is-more flags

#8 · 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits · claim 719f591cf7 · "iVerify reports that the DarkSword-derived P7 stealer hides its server list in logo images, saw thousands of infected iPhones in late December, and names fixed iOS releases and bucket hostnames"
  Garbled: after 'reports that', the P7 stealer is the grammatical subject of 'saw' and 'names'. Fix: '... hides its server list in logo images. The firm saw thousands of infected iPhones in late December and names fixed iOS releases and bucket hostnames to search DNS and proxy logs for.'

#9 · 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees · claim 09bd474ace · "GeoServer host: outbound connections or file reads by the GeoServer process that follow a WPS Execute request."
  A GeoServer process reads files after any WPS Execute request, so 'or file reads' names no sign a reader can hunt, and no cited page gives a baseline. Cut 'or file reads' and keep the outbound-connection sign.

### F17 Classification missing or inconsistent

#5 · 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing · claim c8cecf6d7f · "verification: single-source; sourcing_note: "PaperCut's bulletin and notice are the first-hand account; NCSC-CH, CERT-FR and eSentire report from them.""
  Contradicted by what this fire added to the entry. CISA lists four of the flaws 'based on evidence of active exploitation', and Lupovis looked for itself ('a PaperCut sensor of ours received an XML-RPC call on port 9191'; it also obtained the crew's server log). The sibling entry was moved to multi-source for the same reason. Fix: verification multi-source; rewrite the note to two sentences naming PaperCut, CISA's 30 December listing and Lupovis' own sensor observation; declare both fields in the record.

#6 · 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication · claim 202b151e5e · "classification: {reliability: B, credibility: 2}"
  The primary source is PaperCut's own bulletin on its own product, which the classification rule rates A (vendor PSIRT on its own product); the sibling PaperCut entry carries A. Fix: reliability A and keep classification in the record's fields (B predates this fire, the credibility change did not revisit it).

### Verdict

NEEDS_FIXES (truth: 4, editorial: 3, advisory: 2)

Coverage: no missed angle found (whole-run checks belong to shard s1)
Claims: 61 in scope, 61 with a verdict row (F17 2, F3 8, ok 51)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: ["839d0fbfe9", "59b4554910", "05783ec55c"]
  url_or_quote: "- Requests: an XML-RPC `print-provider.registerPrinter4` call ... ([Lupovis, 2026-12-29](https://www.lupovis.io/blog/papercut-halo2shell-monero-crew-p2s))"
  summary: "The new Lupovis bullet was inserted between the first three Detection bullets and the PaperCut citation on 'Application logs' that covered them, so their first following citation is now Lupovis. That page carries none of them: no 'Development/Beta', device-limit, lib-ext, server.log, Site Server, scan action or outbound-connection wording. PaperCut's 29 December bulletin carries all of it ('Unexpected plug-ins in [install dir]/server/lib-ext/', 'shown as \"Development/Beta Generic Device\"'). Fix: move the Requests bullet below 'Application logs', or end each of the first three bullets (or the third) with the PaperCut 29 December citation."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  claim_id: "629b13fd18"
  url_or_quote: 'cves[CVE-2026-94182] fixed: "26.0.7; 25.0.14; no 24.x fix planned"'
  summary: "Dropped condition, the same defect fixed this iteration on the sibling entry only. The 10 December bulletin says 'Fixed in: PaperCut NG/MF 26.0.7 ...; 25.0.14 ... The Release Station configuration changes in Steps to resolve are also required.' A 26.0.7 server with default settings reads as fixed in this record. Fix: '26.0.7; 25.0.14, plus the 10 December Release Station settings; no 24.x fix planned'."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "74836c3822"
  url_or_quote: "record 2026-12-31T04:33:35Z summary: \"PaperCut's revisions add an unverified device sign and let version 24 sites use 25.0.15\""
  summary: "Drops the condition that the section and the bulletin keep: 'Upgrade to 26.0.8. If something prevents you moving to version 26, 25.0.15 also contains the fixes in this bulletin.' The summary reads as an equal choice for version 24 sites. Fix: 'let version 24 sites that cannot move to 26 use 25.0.15'."
- code: F3
  category: claim-not-supported
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: ["94631a5c03", "042d129af7", "1b7bcb38e4"]
  url_or_quote: "Debian ships fixes for this flaw and CVE-2026-135113: ... trixie 2:4.22.11+dfsg-0+deb13u3 ([Debian, 2026-12-31](https://security-tracker.debian.org/tracker/CVE-2026-135113))"
  summary: "The trixie fix for CVE-2026-125632 ('this flaw') is cited to the CVE-2026-135113 tracker page, which never names CVE-2026-125632; the DLA page covers bookworm only, and no other cited page ties trixie deb13u3 to 125632. The fact is true: https://security-tracker.debian.org/tracker/CVE-2026-125632 (read this iteration) lists 'trixie (security) | 2:4.22.11+dfsg-0+deb13u3 | fixed' (DSA-6719-1). This fire removed that page from sources. Fix: restore it to sources[] and cite it beside the 135113 page in Exposure and in the 31 December section."
- code: F17
  category: classification
  entry: 2026-12-25/papercut-ng-mf-targeted-zero-day-attacks-on-internet-facing
  claim_id: "c8cecf6d7f"
  url_or_quote: "verification: single-source; sourcing_note: \"PaperCut's bulletin and notice are the first-hand account; NCSC-CH, CERT-FR and eSentire report from them.\""
  summary: "Contradicted by what this fire added to the entry. CISA lists four of the flaws 'based on evidence of active exploitation', and Lupovis looked for itself ('a PaperCut sensor of ours received an XML-RPC call on port 9191'; it also obtained the crew's server log). The sibling entry was moved to multi-source for the same reason. Fix: verification multi-source; rewrite the note to two sentences naming PaperCut, CISA's 30 December listing and Lupovis' own sensor observation; declare both fields in the record."
- code: F17
  category: classification
  entry: 2026-12-27/cve-2026-94182-papercut-ng-mf-weak-authentication
  claim_id: "202b151e5e"
  url_or_quote: "classification: {reliability: B, credibility: 2}"
  summary: "The primary source is PaperCut's own bulletin on its own product, which the classification rule rates A (vendor PSIRT on its own product); the sibling PaperCut entry carries A. Fix: reliability A and keep classification in the record's fields (B predates this fire, the credibility change did not revisit it)."
- code: F8
  category: needs-more-research
  class: exploitation
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  url_or_quote: "cves[CVE-2026-120706] status: [patch-available]"
  summary: "The cited Previdian page says 'Public proof-of-concept code is available' and its timeline records 'Public PoC available' besides the 23 December Nuclei template, which the body already reports, yet the cves[] status and tags carry no poc-public. A triage view reading the status sees no public exploit for an internet-facing geo server. Fix: add poc-public to cves[].status and tags (Previdian calls the other PoCs unverified)."
- code: F11
  category: editorial-advisory
  entry: 2026-10-28/deadtag-expired-tag-domains-coruna-darksword-iphone-kits
  claim_id: "719f591cf7"
  url_or_quote: "iVerify reports that the DarkSword-derived P7 stealer hides its server list in logo images, saw thousands of infected iPhones in late December, and names fixed iOS releases and bucket hostnames"
  summary: "Garbled: after 'reports that', the P7 stealer is the grammatical subject of 'saw' and 'names'. Fix: '... hides its server list in logo images. The firm saw thousands of infected iPhones in late December and names fixed iOS releases and bucket hostnames to search DNS and proxy logs for.'"
- code: F11
  category: editorial-advisory
  entry: 2026-12-31/cve-2026-120706-geoserver-wps-file-read-and-ssrf-sees
  claim_id: "09bd474ace"
  url_or_quote: "GeoServer host: outbound connections or file reads by the GeoServer process that follow a WPS Execute request."
  summary: "A GeoServer process reads files after any WPS Execute request, so 'or file reads' names no sign a reader can hunt, and no cited page gives a baseline. Cut 'or file reads' and keep the outbound-connection sign."
```

## Retro

The scope's covered/derived rows carry the next citation's URL without saying it moved: flagging a row whose covering URL changed against HEAD would surface inserted-bullet citation breaks directly.
Grepping the GeoServer HTML copy for dates printed a very large GitHub feature-flag blob; a date lookup should read the extract header only.
