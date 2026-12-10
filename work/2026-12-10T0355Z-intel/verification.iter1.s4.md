**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-10T05:10:42Z · ended_at=2026-12-10T05:18:02Z · duration_seconds=440

## Verification report: 2026-12-10T0355Z-intel (iter1.s4, role first)

### F3 Citation does not support the claim

#1 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim 17351722c8 · "The record dates the code to Linux 4.5 and lists stable fixes in 5.10.259, 6.1.176, 6.12.94, 6.18.36 and 7.0.13"
  The EUVD-2026-38034 affected-products line (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034) also lists 'Linux Linux patch: 5.15.210; Linux Linux patch: 6.6.143;' and 'Linux Linux patch: 7.1'. Two widely deployed LTS branches (5.15, 6.6) are missing from the list the sentence presents as the record's, so a 5.15 or 6.6 operator reads that no fix exists. Add 5.15.210, 6.6.143 and the mainline 7.1.
  class: version

#2 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim 7f8ff40294 · "so the decision is whether the fixed stable kernel (5.10.259, 6.1.176, 6.12.94, 6.18.36 or 7.0.13) is installed"
  Same incomplete list: the EUVD record also gives 5.15.210 and 6.6.143 (and 7.1). The summary also says 'six months after the fix was published' and 'a use-after-free race': no cited page dates the fix (EUVD 'Published Jun 19, 2026' dates the CVE record) and none uses the term use-after-free (EUVD says 'resulting in various bugs', CISA says 'Race Condition'). Complete the list; say 'six months after the CVE record' or give 2026-06-19; use CISA's 'race condition' wording.
  class: version

#3 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim ff1f4ef5f0 · ""fixed": "5.10.259, 6.1.176, 6.12.94, 6.18.36, 7.0.13""
  cves[].fixed omits 5.15.210 and 6.6.143 (and 7.1), all listed as 'Linux Linux patch: …' on EUVD-2026-38034; add them so the field matches the record and the prose once corrected.
  class: version

#4 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim 89bbdb9bab · "The kernel CVE text, carried by the EUVD record, says a classic-BPF program ... is freed immediately by `sk_reuseport_prog_free()` while a concurrent sender may still use it, so replacing the program while traffic arrives gives a use-after-free"
  The record text says 'sk_reuseport_prog_free() is called without waiting for RCU readers to complete, resulting in various bugs' and quotes a KASAN 'vmalloc-out-of-bounds' read; the words use-after-free appear on no cited page. The sentence credits the CVE text with a classification it does not state. Quote 'resulting in various bugs' and mark use-after-free as the composer's reading, or drop it.
  class: attribution

#5 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim 53d65b90ae · "Linux kernel BPF socket reuseport: use-after-free race added to CISA KEV six months after the fix (CVSS 7.8)"
  No cited page says use-after-free (CISA: 'Linux Kernel BPF Reuseport Race Condition Vulnerability'; EUVD: 'resulting in various bugs'), and no page dates the fix itself: the only June date is the EUVD record's 'Published Jun 19, 2026'. Use 'race condition' in the title.
  class: attribution

#6 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim b8417c33f8 · "Linux kernel CVE-2026-52910 (BPF reuseport use-after-free) now on CISA KEV; stable fixes date from June"
  Same unsupported 'use-after-free' term as the title; CISA calls it a 'Race Condition'. 'stable fixes date from June' rests on the EUVD record's publication date, not a fix date.
  class: attribution

#7 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim 94123eb4b9 · "CISA's catalogue and ENISA's EUVD both date the exploitation to 2026-12-09"
  The CISA alert dates only the catalogue addition ('Release Date December 09, 2026 ... CISA has added six new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation'), not when exploitation happened; only EUVD prints 'Exploited since Dec 9, 2026', which the note itself says probably mirrors the catalogue. Say CISA listed it on 2026-12-09 and EUVD flags exploitation since that day.
  class: date

#8 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim 2d03a75f8b · "(low confidence) check that hosts run a kernel at or above the fixed stable release of their branch or the distribution's backport of the June fix ... ([CISA, 2026-12-09])"
  (low confidence) The CISA alert lists six KEV additions and BOD 26-04 boilerplate; it names no fixed release, backport or June fix. The clause's facts (fixed stable releases, the June date) rest on the EUVD record, so cite that page for them and keep CISA for the listing.
  class: fix

#11 · 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated · claim 6431d05364 · "because a compromised member exposes the cluster's SSH keys"
  Cisco's advisory says 'private SSH keys that were used for this communication could be accessed on a compromised appliance'. The summary drops the hedge; write 'could expose' (the body keeps 'could be read').
  class: modality

#14 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · claim 896674b048 · "(low confidence) relayed by Reuters and The Next Web"
  (low confidence) The Gulf News page is a Gulf News article by its own author that says 'The New York Times reported on Friday, citing US officials' and credits Reuters only for 'did not immediately respond to requests for comment, according to Reuters' and one CrowdStrike line. It does not say Reuters relayed the NYT report; the same 'Gulf News (Reuters)' publisher label sits in sources[] and the section citations. Say 'relayed by Gulf News and The Next Web' or drop the Reuters label.
  class: attribution

#15 · 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse · claim 868b9aa457 · "(low confidence) Officials said China-linked hackers using ARTEX look likely to have hit both"
  (low confidence) The Next Web writes 'China-linked hackers using Artex also look likely to have hit the FBI’s National Crime Information Center and the Agriculture Department, some officials and experts said.' The section turns 'some officials and experts' into 'Officials'; keep the bound ('some officials and experts').
  class: modality

### F8 Needs more research

#12 · 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated · "**Exposure:** every physical and virtual appliance with an Anti-Spam engine earlier than 3.13.3-118 is affected regardless of configuration"
  Cisco's advisory carries three triage facts the entry drops: (1) how to tell the engine version, 'run antispamstatus ironport' or 'antispamstatus multiscan' (Exposure names the threshold but not the check); (2) root access means 'attackers may remove or hide evidence of exploitation', so Cisco recommends cross-checking network and firewall logs outside the device for unexpected uploads from the appliance, which qualifies a clean on-box grep; (3) step 1 of the virtual-appliance recovery is 'Record forensics information before continuing ... Upgrading, rebooting, or reloading a compromised instance may destroy forensic data' (the older Cisco ESA entry keeps this), and for a physical appliance Cisco says to contact TAC with remote access enabled. Add the three to Exposure, Detection and Defender takeaway.

### F11 Editorial / less-is-more flags

#10 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · "added to CISA KEV six months after the fix"
  Duration in title and summary instead of the date it rests on (EUVD record published 2026-06-19, listing 2026-12-09, 173 days); write the dates.

#13 · 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated · "references: []"
  The store already holds 2026-10-15/cve-2026-76519-cisco-secure-email-gateway-file-write-root (another exploited, unauthenticated root flaw in the same product, whose headline counts a 'second exploited root flaw in four weeks') and shares the entities product:cisco-secure-email-gateway and product:cisco-asyncos. The CVE differs, so a new entry is right, but it should declare the older entry in references[] as a distinct finding.

#16 · 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce · "Broadcom's Java4Shell advisory lists Data Loss Prevention, LiveUpdate Administrator and, since 2026-12-08, Symantec Endpoint Protection Manager as affected, with no fixed build stated on the page."
  Record type (check 10h, v4.112): the delta is three Broadcom products added as affected with no fix, mitigation or exploitation, and the section tells the reader nothing to do. SEPM and DLP are widely deployed, so the main agent may keep it as a reader-facing update; if the entry has no action for them, consider an internal record, or add the stated pointer (SEPM advisory 39924, the Symantec Protection Bulletin) as the action.

### F12 Single-source item without its flag

#9 · 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after · claim a33d9a3b6b · ""verification": "multi-source""
  (low confidence) The sourcing_note says 'the EUVD flag probably mirrors the catalogue', so exploitation rests on CISA's listing alone and the EUVD record republishes the kernel CNA text; who looked is one party for exploitation. Consider verification single-source with the CISA carve-out stated in the note, or explain what the second independent look is.

### Verdict

NEEDS_FIXES (truth: 8, editorial: 1, advisory: 7)

Coverage: no missed angle found in shard s4 (whole-run checks 19 and 20 belong to s1)
Claims: 69 in scope, 69 with a verdict row (F12 1, F3 11, ok 56, unreadable 1)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  claim_id: 17351722c8
  url_or_quote: "The record dates the code to Linux 4.5 and lists stable fixes in 5.10.259, 6.1.176, 6.12.94, 6.18.36 and 7.0.13"
  summary: "The EUVD-2026-38034 affected-products line (https://euvd.enisa.europa.eu/vulnerability/EUVD-2026-38034) also lists 'Linux Linux patch: 5.15.210; Linux Linux patch: 6.6.143;' and 'Linux Linux patch: 7.1'. Two widely deployed LTS branches (5.15, 6.6) are missing from the list the sentence presents as the record's, so a 5.15 or 6.6 operator reads that no fix exists. Add 5.15.210, 6.6.143 and the mainline 7.1."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  claim_id: 7f8ff40294
  url_or_quote: "so the decision is whether the fixed stable kernel (5.10.259, 6.1.176, 6.12.94, 6.18.36 or 7.0.13) is installed"
  summary: "Same incomplete list: the EUVD record also gives 5.15.210 and 6.6.143 (and 7.1). The summary also says 'six months after the fix was published' and 'a use-after-free race': no cited page dates the fix (EUVD 'Published Jun 19, 2026' dates the CVE record) and none uses the term use-after-free (EUVD says 'resulting in various bugs', CISA says 'Race Condition'). Complete the list; say 'six months after the CVE record' or give 2026-06-19; use CISA's 'race condition' wording."
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  claim_id: ff1f4ef5f0
  url_or_quote: "\"fixed\": \"5.10.259, 6.1.176, 6.12.94, 6.18.36, 7.0.13\""
  summary: "cves[].fixed omits 5.15.210 and 6.6.143 (and 7.1), all listed as 'Linux Linux patch: …' on EUVD-2026-38034; add them so the field matches the record and the prose once corrected."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  claim_id: 89bbdb9bab
  url_or_quote: "The kernel CVE text, carried by the EUVD record, says a classic-BPF program ... is freed immediately by `sk_reuseport_prog_free()` while a concurrent sender may still use it, so replacing the program while traffic arrives gives a use-after-free"
  summary: "The record text says 'sk_reuseport_prog_free() is called without waiting for RCU readers to complete, resulting in various bugs' and quotes a KASAN 'vmalloc-out-of-bounds' read; the words use-after-free appear on no cited page. The sentence credits the CVE text with a classification it does not state. Quote 'resulting in various bugs' and mark use-after-free as the composer's reading, or drop it."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  claim_id: 53d65b90ae
  url_or_quote: "Linux kernel BPF socket reuseport: use-after-free race added to CISA KEV six months after the fix (CVSS 7.8)"
  summary: "No cited page says use-after-free (CISA: 'Linux Kernel BPF Reuseport Race Condition Vulnerability'; EUVD: 'resulting in various bugs'), and no page dates the fix itself: the only June date is the EUVD record's 'Published Jun 19, 2026'. Use 'race condition' in the title."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  claim_id: b8417c33f8
  url_or_quote: "Linux kernel CVE-2026-52910 (BPF reuseport use-after-free) now on CISA KEV; stable fixes date from June"
  summary: "Same unsupported 'use-after-free' term as the title; CISA calls it a 'Race Condition'. 'stable fixes date from June' rests on the EUVD record's publication date, not a fix date."
- code: F3
  category: claim-not-supported
  class: date
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  claim_id: 94123eb4b9
  url_or_quote: "CISA's catalogue and ENISA's EUVD both date the exploitation to 2026-12-09"
  summary: "The CISA alert dates only the catalogue addition ('Release Date December 09, 2026 ... CISA has added six new vulnerabilities to its Known Exploited Vulnerabilities (KEV) Catalog, based on evidence of active exploitation'), not when exploitation happened; only EUVD prints 'Exploited since Dec 9, 2026', which the note itself says probably mirrors the catalogue. Say CISA listed it on 2026-12-09 and EUVD flags exploitation since that day."
- code: F3
  category: claim-not-supported
  class: fix
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  claim_id: 2d03a75f8b
  url_or_quote: "(low confidence) check that hosts run a kernel at or above the fixed stable release of their branch or the distribution's backport of the June fix ... ([CISA, 2026-12-09])"
  summary: "(low confidence) The CISA alert lists six KEV additions and BOD 26-04 boilerplate; it names no fixed release, backport or June fix. The clause's facts (fixed stable releases, the June date) rest on the EUVD record, so cite that page for them and keep CISA for the listing."
- code: F12
  category: single-source-flag-missing
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  claim_id: a33d9a3b6b
  url_or_quote: "\"verification\": \"multi-source\""
  summary: "(low confidence) The sourcing_note says 'the EUVD flag probably mirrors the catalogue', so exploitation rests on CISA's listing alone and the EUVD record republishes the kernel CNA text; who looked is one party for exploitation. Consider verification single-source with the CISA carve-out stated in the note, or explain what the second independent look is."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-52910-linux-kernel-bpf-socket-reuseport-use-after
  url_or_quote: "added to CISA KEV six months after the fix"
  summary: "Duration in title and summary instead of the date it rests on (EUVD record published 2026-06-19, listing 2026-12-09, 173 days); write the dates."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated
  claim_id: 6431d05364
  url_or_quote: "because a compromised member exposes the cluster's SSH keys"
  summary: "Cisco's advisory says 'private SSH keys that were used for this communication could be accessed on a compromised appliance'. The summary drops the hedge; write 'could expose' (the body keeps 'could be read')."
- code: F8
  category: needs-more-research
  entry: 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated
  url_or_quote: "**Exposure:** every physical and virtual appliance with an Anti-Spam engine earlier than 3.13.3-118 is affected regardless of configuration"
  summary: "Cisco's advisory carries three triage facts the entry drops: (1) how to tell the engine version, 'run antispamstatus ironport' or 'antispamstatus multiscan' (Exposure names the threshold but not the check); (2) root access means 'attackers may remove or hide evidence of exploitation', so Cisco recommends cross-checking network and firewall logs outside the device for unexpected uploads from the appliance, which qualifies a clean on-box grep; (3) step 1 of the virtual-appliance recovery is 'Record forensics information before continuing ... Upgrading, rebooting, or reloading a compromised instance may destroy forensic data' (the older Cisco ESA entry keeps this), and for a physical appliance Cisco says to contact TAC with remote access enabled. Add the three to Exposure, Detection and Defender takeaway."
- code: F11
  category: editorial-advisory
  entry: 2026-12-10/cve-2026-131530-cisco-secure-email-gateway-unauthenticated
  url_or_quote: "references: []"
  summary: "The store already holds 2026-10-15/cve-2026-76519-cisco-secure-email-gateway-file-write-root (another exploited, unauthenticated root flaw in the same product, whose headline counts a 'second exploited root flaw in four weeks') and shares the entities product:cisco-secure-email-gateway and product:cisco-asyncos. The CVE differs, so a new entry is right, but it should declare the older entry in references[] as a distinct finding."
- code: F3
  category: claim-not-supported
  class: attribution
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  claim_id: 896674b048
  url_or_quote: "(low confidence) relayed by Reuters and The Next Web"
  summary: "(low confidence) The Gulf News page is a Gulf News article by its own author that says 'The New York Times reported on Friday, citing US officials' and credits Reuters only for 'did not immediately respond to requests for comment, according to Reuters' and one CrowdStrike line. It does not say Reuters relayed the NYT report; the same 'Gulf News (Reuters)' publisher label sits in sources[] and the section citations. Say 'relayed by Gulf News and The Next Web' or drop the Reuters label."
- code: F3
  category: claim-not-supported
  class: modality
  entry: 2026-10-22/artex-storm-0940-agentic-llm-pentest-spraying-oauth-abuse
  claim_id: 868b9aa457
  url_or_quote: "(low confidence) Officials said China-linked hackers using ARTEX look likely to have hit both"
  summary: "(low confidence) The Next Web writes 'China-linked hackers using Artex also look likely to have hit the FBI’s National Crime Information Center and the Agriculture Department, some officials and experts said.' The section turns 'some officials and experts' into 'Officials'; keep the bound ('some officials and experts')."
- code: F11
  category: editorial-advisory
  entry: 2026-11-18/cve-2026-114938-java4shell-openjdk-avx512-base64-decoder-rce
  url_or_quote: "Broadcom's Java4Shell advisory lists Data Loss Prevention, LiveUpdate Administrator and, since 2026-12-08, Symantec Endpoint Protection Manager as affected, with no fixed build stated on the page."
  summary: "Record type (check 10h, v4.112): the delta is three Broadcom products added as affected with no fix, mitigation or exploitation, and the section tells the reader nothing to do. SEPM and DLP are widely deployed, so the main agent may keep it as a reader-facing update; if the entry has no action for them, consider an internal record, or add the stated pointer (SEPM advisory 39924, the Symantec Protection Bulletin) as the action."
```

## Retro

The Synology revision table and the Broadcom revision log were the only fresh-read pages that mattered; the three fresh fetches reproduced the cached bodies exactly, so a cache-first read would have been enough.
A scope row for the Linux entry's version list would be cheaper if the ledger passages quoted the affected-products line whole, since the omission of 5.15.210 and 6.6.143 sits at the tail of a long line.
none beyond that
