**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-17T05:19:50Z · ended_at=2026-12-17T05:25:48Z · duration_seconds=358

## Verification report: 2026-12-17T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1-3 (Cisco F3 heap/November date/immediate_action): confirmed fixed. Exploitation reads 'PSIRT became aware in November 2026' on title-adjacent surfaces, 'heap-based' appears only attributed to CISA (summary and body), Cisco page carries 'improper handling of an internal buffer' and the November sentence.
- 4 (Cisco F14 'each of which' overreach): confirmed fixed. Body now says three could bypass or hijack and CVE-2026-131526 could let one cancel another user's login, matching Cisco's four advisory entries.
- 5 (Cisco F8 fixed versions): confirmed fixed. Body, actions[0] and companion cves[].fixed carry the SSL VPN advisory's Fixed Releases table (ASA 9.20.4.54, 9.22.3.50, 9.24.10.3; FTD 7.4.12-HZ-3, 7.6.10-ES-1, 10.1.1-F-2, 10.1.1-E-1; other trains migrate) and match the page and THN.
- 6, 8, 9 (companion affected wording): confirmed fixed. Now states Cisco's affirmative condition (remote SSL VPN and a tunnel group needing interactive follow-up such as LDAP, RADIUS or LOCAL).
- 7 (CVE-2026-131527 vector): confirmed fixed. user-interaction matches Cisco vector UI:R.
- 14 (unbound Cisco registry keys): confirmed fixed. Registry diff folds both names as aliases of the existing ASA and FTD keys; entities_added lists the five remaining keys and the facts line says 5.
- 15 (run-record carve-out line): confirmed fixed. Line 573 lists Drupal core and Dirty Wrap only; Redis (multi-source) is gone.
- 26 (Axpo agency attribution): confirmed fixed. sourcing_note now credits agency copy to SRF (raw page sda/horm;hosb;lehl) and watson.ch ((hkl/awp/sda)) and says Aargauer Politik reports the same statement without agency copy.
- New: one run-record note (line 571) says FortiWeb's flaw was first reported in the window; it was disclosed 2026-12-09 (F4, run record). One low-confidence F3 on cves[CVE-2026-131524].affected boundary wording.

### F3 Citation does not support the claim

#1 · 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap · claim 68b1f6281c · "cves[CVE-2026-131524].affected: "ASA and FTD releases before the first fixed releases of Cisco's September 2026 hardening advisory, with SSL VPN or IKEv2 remote access with client services enabled""
  (low confidence) 'releases before the first fixed releases' is the entry's own boundary wording, not Cisco's: the cited Cisco advisory says only that the flaw 'affects Cisco devices if they are running a vulnerable release' and is 'fixed in the first fixed releases that are listed in the security hardening advisory'. Censys (cited) lists as vulnerable 'releases before 9.16.4.103 ..., 9.20.4.49 ... plus hot fix builds 9.18.4.135, 9.20.4.235 ...', so hot-fix builds numerically above a first-fixed number are also affected and a numeric 'before' reading misleads. Say 'a vulnerable release (Cisco's Fixed Software section; Censys lists the affected builds)' or quote Cisco's wording.
  class: version

### F4 Unsupported / hallucinated facts

#2 · runs/2026-12-17/2026-12-17T0355Z-intel · "run-record note, line 571: "The Barracuda and FortiWeb entries are critical on the same bar: an exploited, unauthenticated flaw on mail and edge infrastructure, first reported in the window""
  True for Barracuda (advisory 2026-12-16) but not for FortiWeb: the FortiWeb entry's own text dates Fortinet's advisory FG-IR-26-280 to 2026-12-09 and NCSC-CH's advisory to 2026-12-10, and the entry was created by run 2026-12-11T0355Z-intel (discovered_at 2026-12-11), so the flaw was first reported before this window; only CISA's KEV listing (2026-12-16) is new in it. Reword the FortiWeb half to say its exploitation was first reported by CISA's listing in the window although the flaw was disclosed on 2026-12-09 (the FortiWeb shard owns whether critical then still clears the bar).
  class: date

### Verdict

NEEDS_FIXES (truth: 1, editorial: 0, advisory: 1)

Coverage: no missed angle found (whole-run checks not run in a post-fix pass)
Claims: 40 in scope, 40 with a verdict row (F3 1, ok 39)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: version
  entry: 2026-12-17/cisco-asa-and-ftd-cve-2026-131524-vpn-web-server-heap
  claim_id: "68b1f6281c"
  url_or_quote: "cves[CVE-2026-131524].affected: \"ASA and FTD releases before the first fixed releases of Cisco's September 2026 hardening advisory, with SSL VPN or IKEv2 remote access with client services enabled\""
  summary: "(low confidence) 'releases before the first fixed releases' is the entry's own boundary wording, not Cisco's: the cited Cisco advisory says only that the flaw 'affects Cisco devices if they are running a vulnerable release' and is 'fixed in the first fixed releases that are listed in the security hardening advisory'. Censys (cited) lists as vulnerable 'releases before 9.16.4.103 ..., 9.20.4.49 ... plus hot fix builds 9.18.4.135, 9.20.4.235 ...', so hot-fix builds numerically above a first-fixed number are also affected and a numeric 'before' reading misleads. Say 'a vulnerable release (Cisco's Fixed Software section; Censys lists the affected builds)' or quote Cisco's wording."
- code: F4
  category: hallucinated-fact
  class: date
  entry: runs/2026-12-17/2026-12-17T0355Z-intel
  url_or_quote: "run-record note, line 571: \"The Barracuda and FortiWeb entries are critical on the same bar: an exploited, unauthenticated flaw on mail and edge infrastructure, first reported in the window\""
  summary: "True for Barracuda (advisory 2026-12-16) but not for FortiWeb: the FortiWeb entry's own text dates Fortinet's advisory FG-IR-26-280 to 2026-12-09 and NCSC-CH's advisory to 2026-12-10, and the entry was created by run 2026-12-11T0355Z-intel (discovered_at 2026-12-11), so the flaw was first reported before this window; only CISA's KEV listing (2026-12-16) is new in it. Reword the FortiWeb half to say its exploitation was first reported by CISA's listing in the window although the flaw was disclosed on 2026-12-09 (the FortiWeb shard owns whether critical then still clears the bar)."
```

## Retro

The scope file is large because one Cisco row carries up to ten 'mentions' lines per page; the pages block plus one cat of each cached body answered every claim, so a --no-mentions view would cut reading cost at equal rigour.
Run-record notes name other shards' entries (FortiWeb, Barracuda), so verifying the note needs a quick read of those entries; listing the entry path beside each changed note line in the brief would save the lookups.
