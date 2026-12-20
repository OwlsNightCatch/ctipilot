**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T04:39:12Z · ended_at=2026-12-20T04:45:07Z · duration_seconds=355

## Verification report: 2026-12-20T0355Z-intel (iter1.s1, role first)

### F3 Citation does not support the claim

#1 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim 502d5fe0d3 · "Samba points to server-trust accounts (userAccountControl bit 8192) that are not known domain controllers, primaryGroupID 512 or 516 without reason, well-known SIDs such as S-1-5-18 outside the domain on objects that are not foreignSecurityPrincipal, and unexpected privileged-group changes ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125636.html))"
  The cited CVE-2026-125636 page carries only 'accounts with UF_SERVER_TRUST_ACCOUNT (8192) in userAccountControl that are not known domain controllers, and ... unexpected changes of privileged groups'. 'primaryGroupID is 512 (Domain Admins), 516 (Domain Controllers) or another privileged group without a reason' is on the CVE-2026-135112 page, and 'objectSid of a well-known SID outside of the domain, e.g. S-1-5-18, that are not foreignSecurityPrincipal objects' is on the CVE-2026-142144 page; neither is cited in this clause. Split the sentence and cite each audit hint to its own advisory (135112 for primaryGroupID, 142144 for the well-known SID).
  class: uncited

### F8 Needs more research

#3 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · "BSI CERT-Bund's advisory of 2026-12-17 rates the release severity high"
  The release fixes 15 CVEs (the BSI page lists CVE-2026-120375, 125632, 125636, 135112, 135113, 135115, 142144-142147, 142149, 151236, 154252-154254; the Samba index row lists the same 15) and the entry covers 8 without saying so. The omitted CVE-2026-154253 (https://www.samba.org/samba/security/CVE-2026-154253.html: 'An unauthenticated attacker can make the embedded Heimdal KDC of a Samba AD DC with PKINIT enabled write behind the end of a heap buffer', CVSS 7.5, 'PKINIT is not enabled by default', workaround 'Disable PKINIT in the KDC') and CVE-2026-120375 (https://www.samba.org/samba/security/CVE-2026-120375.html: unauthenticated client makes the AD DC KDC/kpasswd/WINS allocate up to 256 MB per connection, CVSS 7.5, default configuration affected, no workaround) are further pre-authentication flaws on the same domain controllers the entry tells readers to upgrade first, and PKINIT is typically enabled for smart-card logon. Add one sentence naming the count (15 CVEs, 8 covered) and these two.

#4 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · "**Exposure:** every Samba server before 4.25.4, 4.24.11 and 4.23.15; CVE-2026-125632 reaches standalone servers, domain members and domain controllers"
  Exposure qualifiers the sources state are missing: the CVE-2026-135113 page says '32-bit systems are not affected by the overflow' (it is 64-bit only, via talloc truncation of a >4 GB size), and the CVE-2026-125632 page says that before Samba 4.16.0 svcctl runs 'inside the smbd process serving the attacker's own connection', so only that process's memory is exposed and the demonstrated credential theft 'was not tested' there. The CVE-2026-151236 page also says programs 'are only protected once they are compiled against the talloc.h header of talloc 2.6.0' and distributions building against a system talloc must update talloc and rebuild Samba, which matters for the Debian fix the Exposure line discusses. One clause each would let a Tier 2 responder scope exposure.

### F11 Editorial / less-is-more flags

#5 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim eccdc562be · "A secondary outlet's statement that CVE-2026-125632 is exploited is not carried, because no first-hand source says so."
  Second sentence of sourcing_note is composition rationale about an unnamed outlet that no cited page identifies (the statement is on https://www.linuxcompatible.org/story/samba-4254-42411-and-42315-patches-15-flaws-several-enabling-full-domain-takeover/: 'CVE-2026-125632 is the one being exploited'). sourcing_note should be two sentences of provenance; either name the outlet and say Samba's advisory does not state exploitation, or drop the sentence (the body already says the advisory does not state exploitation in the wild).

### F12 Single-source item without its flag

#2 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim c1c2236b21 · "verification: multi-source"
  The entry's own sourcing_note says 'Samba's advisories are the sole assessor of the flaws ... BSI and the Debian tracker restate the release and the distribution's own fix state'. The eight Samba pages are one vendor, the BSI page ('Samba Security Announcement vom 2026-12-17' references) is a restatement of them, and the Debian tracker only states Debian's own package state. Under the rule that a vendor advisory and CERT restatements count once, this is a single-source item: set verification to the single-source value (the SonicWall SMA 1000 entry, with NCSC-CH and CERT-FR restating the PSIRT, carries `single-source`) and keep the provenance sentence.

### Verdict

NEEDS_FIXES (truth: 1, editorial: 3, advisory: 1)

Coverage: no missed angle found (in-window searches on exploited zero-days, Swiss canton/municipal incidents and Samba exploitation surfaced nothing the store lacks; the Exchange OWA flaw and Cisco ASA/FTD are already entries). One F8 on the Samba release's 7 uncovered CVEs.
Claims: 36 in scope, 36 with a verdict row (F12 1, F3 1, ok 34)

### Findings summary (machine-readable)

```yaml
- code: F3
  category: claim-not-supported
  class: uncited
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "502d5fe0d3"
  url_or_quote: "Samba points to server-trust accounts (userAccountControl bit 8192) that are not known domain controllers, primaryGroupID 512 or 516 without reason, well-known SIDs such as S-1-5-18 outside the domain on objects that are not foreignSecurityPrincipal, and unexpected privileged-group changes ([Samba Team, 2026-12-17](https://www.samba.org/samba/security/CVE-2026-125636.html))"
  summary: "The cited CVE-2026-125636 page carries only 'accounts with UF_SERVER_TRUST_ACCOUNT (8192) in userAccountControl that are not known domain controllers, and ... unexpected changes of privileged groups'. 'primaryGroupID is 512 (Domain Admins), 516 (Domain Controllers) or another privileged group without a reason' is on the CVE-2026-135112 page, and 'objectSid of a well-known SID outside of the domain, e.g. S-1-5-18, that are not foreignSecurityPrincipal objects' is on the CVE-2026-142144 page; neither is cited in this clause. Split the sentence and cite each audit hint to its own advisory (135112 for primaryGroupID, 142144 for the well-known SID)."
- code: F12
  category: single-source-flag-missing
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "c1c2236b21"
  url_or_quote: "verification: multi-source"
  summary: "The entry's own sourcing_note says 'Samba's advisories are the sole assessor of the flaws ... BSI and the Debian tracker restate the release and the distribution's own fix state'. The eight Samba pages are one vendor, the BSI page ('Samba Security Announcement vom 2026-12-17' references) is a restatement of them, and the Debian tracker only states Debian's own package state. Under the rule that a vendor advisory and CERT restatements count once, this is a single-source item: set verification to the single-source value (the SonicWall SMA 1000 entry, with NCSC-CH and CERT-FR restating the PSIRT, carries `single-source`) and keep the provenance sentence."
- code: F8
  category: needs-more-research
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  url_or_quote: "BSI CERT-Bund's advisory of 2026-12-17 rates the release severity high"
  summary: "The release fixes 15 CVEs (the BSI page lists CVE-2026-120375, 125632, 125636, 135112, 135113, 135115, 142144-142147, 142149, 151236, 154252-154254; the Samba index row lists the same 15) and the entry covers 8 without saying so. The omitted CVE-2026-154253 (https://www.samba.org/samba/security/CVE-2026-154253.html: 'An unauthenticated attacker can make the embedded Heimdal KDC of a Samba AD DC with PKINIT enabled write behind the end of a heap buffer', CVSS 7.5, 'PKINIT is not enabled by default', workaround 'Disable PKINIT in the KDC') and CVE-2026-120375 (https://www.samba.org/samba/security/CVE-2026-120375.html: unauthenticated client makes the AD DC KDC/kpasswd/WINS allocate up to 256 MB per connection, CVSS 7.5, default configuration affected, no workaround) are further pre-authentication flaws on the same domain controllers the entry tells readers to upgrade first, and PKINIT is typically enabled for smart-card logon. Add one sentence naming the count (15 CVEs, 8 covered) and these two."
- code: F8
  category: needs-more-research
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  url_or_quote: "**Exposure:** every Samba server before 4.25.4, 4.24.11 and 4.23.15; CVE-2026-125632 reaches standalone servers, domain members and domain controllers"
  summary: "Exposure qualifiers the sources state are missing: the CVE-2026-135113 page says '32-bit systems are not affected by the overflow' (it is 64-bit only, via talloc truncation of a >4 GB size), and the CVE-2026-125632 page says that before Samba 4.16.0 svcctl runs 'inside the smbd process serving the attacker's own connection', so only that process's memory is exposed and the demonstrated credential theft 'was not tested' there. The CVE-2026-151236 page also says programs 'are only protected once they are compiled against the talloc.h header of talloc 2.6.0' and distributions building against a system talloc must update talloc and rebuild Samba, which matters for the Debian fix the Exposure line discusses. One clause each would let a Tier 2 responder scope exposure."
- code: F11
  category: editorial-advisory
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "eccdc562be"
  url_or_quote: "A secondary outlet's statement that CVE-2026-125632 is exploited is not carried, because no first-hand source says so."
  summary: "Second sentence of sourcing_note is composition rationale about an unnamed outlet that no cited page identifies (the statement is on https://www.linuxcompatible.org/story/samba-4254-42411-and-42315-patches-15-flaws-several-enabling-full-domain-takeover/: 'CVE-2026-125632 is the one being exploited'). sourcing_note should be two sentences of provenance; either name the outlet and say Samba's advisory does not state exploitation, or drop the sentence (the body already says the advisory does not state exploitation in the wild)."
```

## Retro

The claim ledger's passage pointers were mostly right, but the entry's own cited pages needed a full read anyway to settle adjacency (the Detection clause cited to one advisory carried hints from two others); a ledger flag when a clause lists items that map to several cited pages would save that read.
The ledger does not list sibling CVEs of a cited advisory release, so check 19 needed manual fetches of seven uncovered Samba pages; a `release siblings` line in the scope header (from the CERT page's CVE list versus the entry's cves[]) would do it.
