**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-20T04:51:07Z · ended_at=2026-12-20T04:55:29Z · duration_seconds=262

## Verification report: 2026-12-20T0355Z-intel (iter2.s1, role post-fix)

### Deltas

- 1 (F3 Detection uncited audit hints): confirmed fixed. The clause is split and each hint now cites the page that states it (125636 for UF_SERVER_TRUST_ACCOUNT 8192, 135112 for primaryGroupID 512/516, 142144 for the well-known SID S-1-5-18); all three read on the cached pages.
- 2 (F12 verification): confirmed fixed. verification is single-source, the sourcing note names the vendor advisories as the sole assessor, and run-record line 566 carries the carve-out.
- 3 (F8 omitted CVEs): partly fixed. CVE-2026-120375 and CVE-2026-154253 are in the body, cves[] and sources[] and the 15-CVE count is cited to BSI (published 2026-12-17, 15 ids). Still missing: the five other CVEs are not named or scoped, and CVE-2026-142147 (8.8, any domain user, RCE demonstrated, no workaround) is as serious as those covered. New finding 1. sources[] also now holds both new URLs three times (finding 4).
- 4 (F8 exposure qualifiers): confirmed fixed. 32-bit exemption (135113 page), pre-4.16.0 smbd scope with 'this was not tested' (125632 page) and the system-talloc rebuild (151236 page) are each stated and cited correctly.
- 5 (F11 sourcing note): confirmed fixed. The sentence about an unnamed outlet is gone; run-record line 565 names linuxcompatible.org, and its page does say 'CVE-2026-125632 is the one being exploited' and 'one actively being exploited', so the note is true.

### F8 Needs more research

#1 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim 338b5719cb · "BSI CERT-Bund rates the release severity high and lists 15 CVEs"
  Delta 3 is only partly fixed: the sentence now gives the 15-CVE count but never says the entry covers 10 of the 15 or what the other five are (CVE-2026-142145, 142146, 142147, 154252, 154254, all on the BSI list and the Samba index row). One of them is as serious as the flaws the entry does cover: https://www.samba.org/samba/security/CVE-2026-142147.html says 'in practice any authenticated domain user can trigger the overflow' in the embedded Heimdal KDC, 'the reporter demonstrated remote code execution as root on one specific build' together with CVE-2026-154254, CVSS 8.8, 'There is no workaround.' The entry meanwhile adds the 7.5 memory-allocation flaw CVE-2026-120375. Add one clause: this entry covers 10 of the 15, and name CVE-2026-142147 (8.8, KDC heap overflow reachable by any domain user, RCE demonstrated with CVE-2026-154254, no workaround) with its page, or say the remaining five are not assessed here.
  class: count

#3 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim e6f5da3740 · "In directory audit logs Samba points to server-trust accounts (userAccountControl bit 8192) that are not known domain controllers"
  The three cited pages (CVE-2026-125636, 135112, 142144) all name the telemetry: 'The log levels dsdb_audit, dsdb_json_audit, dsdb_group_audit and dsdb_group_json_audit can help, see 'man smb.conf' for details.' The Detection line says only 'directory audit logs', so a responder cannot tell which Samba audit log levels to enable or search. Name dsdb_audit and dsdb_group_audit (and their JSON variants) in the clause.
  class: uncited

### F11 Editorial / less-is-more flags

#4 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · "sources: CVE-2026-120375.html and CVE-2026-154253.html"
  sources[] lists https://www.samba.org/samba/security/CVE-2026-120375.html and https://www.samba.org/samba/security/CVE-2026-154253.html three times each (the fix of delta 3 appended them more than once). Keep one record per URL.

#5 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim 11aa8023b5 · "where a distribution has no fixed package yet (Debian bookworm as of 2026-12-20), restrict TCP 139 and 445 to trusted clients and set restrict anonymous = 2 if no client needs anonymous IPC$."
  Both interim measures come from the CVE-2026-125632 page and cover that flaw only; the page for CVE-2026-135113 (the DC flaw the body ranks first) says 'There is no workaround' and its LDAP, LDAPS and Global Catalog ports are not on 139/445. A DC on Debian bookworm gets no interim cover for the pre-auth LDAP overflow from this action. Say in the action that the interim steps limit CVE-2026-125632 only.

### F14 Quantifier without source

#2 · 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure · claim 7a58bdb323 · "Three authenticated flaws give domain takeover, and two more pre-authentication flaws hit domain controllers."
  The count is a subset the entry derives and its scope ('authenticated') does not isolate the three: https://www.samba.org/samba/security/CVE-2026-135115.html says 'On an AD DC this allows taking over the domain' and the entry's own cves[] rates it post-auth (8.8), so four post-auth flaws in the entry take over a domain (CVE-2026-142147, not covered, adds a fifth route to code execution as root on the KDC). The body clause is right because it says 'a low-privileged account' and 'no workaround'; the summary lost both. Reword to 'Three flaws reachable over the network by a low-privileged domain account give domain takeover (CVE-2026-135115 does the same from a local account)'.
  class: count

### Verdict

NEEDS_FIXES (truth: 1, editorial: 2, advisory: 2)

Coverage: post-fix pass, no whole-run check; the omitted-CVE gap is finding 1 (F8)
Claims: 42 in scope, 42 with a verdict row (F14 1, ok 41)

### Findings summary (machine-readable)

```yaml
- code: F8
  category: needs-more-research
  class: count
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "338b5719cb"
  url_or_quote: "BSI CERT-Bund rates the release severity high and lists 15 CVEs"
  summary: "Delta 3 is only partly fixed: the sentence now gives the 15-CVE count but never says the entry covers 10 of the 15 or what the other five are (CVE-2026-142145, 142146, 142147, 154252, 154254, all on the BSI list and the Samba index row). One of them is as serious as the flaws the entry does cover: https://www.samba.org/samba/security/CVE-2026-142147.html says 'in practice any authenticated domain user can trigger the overflow' in the embedded Heimdal KDC, 'the reporter demonstrated remote code execution as root on one specific build' together with CVE-2026-154254, CVSS 8.8, 'There is no workaround.' The entry meanwhile adds the 7.5 memory-allocation flaw CVE-2026-120375. Add one clause: this entry covers 10 of the 15, and name CVE-2026-142147 (8.8, KDC heap overflow reachable by any domain user, RCE demonstrated with CVE-2026-154254, no workaround) with its page, or say the remaining five are not assessed here."
- code: F14
  category: quantifier-without-source
  class: count
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "7a58bdb323"
  url_or_quote: "Three authenticated flaws give domain takeover, and two more pre-authentication flaws hit domain controllers."
  summary: "The count is a subset the entry derives and its scope ('authenticated') does not isolate the three: https://www.samba.org/samba/security/CVE-2026-135115.html says 'On an AD DC this allows taking over the domain' and the entry's own cves[] rates it post-auth (8.8), so four post-auth flaws in the entry take over a domain (CVE-2026-142147, not covered, adds a fifth route to code execution as root on the KDC). The body clause is right because it says 'a low-privileged account' and 'no workaround'; the summary lost both. Reword to 'Three flaws reachable over the network by a low-privileged domain account give domain takeover (CVE-2026-135115 does the same from a local account)'."
- code: F8
  category: needs-more-research
  class: uncited
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "e6f5da3740"
  url_or_quote: "In directory audit logs Samba points to server-trust accounts (userAccountControl bit 8192) that are not known domain controllers"
  summary: "The three cited pages (CVE-2026-125636, 135112, 142144) all name the telemetry: 'The log levels dsdb_audit, dsdb_json_audit, dsdb_group_audit and dsdb_group_json_audit can help, see 'man smb.conf' for details.' The Detection line says only 'directory audit logs', so a responder cannot tell which Samba audit log levels to enable or search. Name dsdb_audit and dsdb_group_audit (and their JSON variants) in the clause."
- code: F11
  category: editorial-advisory
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  url_or_quote: "sources: CVE-2026-120375.html and CVE-2026-154253.html"
  summary: "sources[] lists https://www.samba.org/samba/security/CVE-2026-120375.html and https://www.samba.org/samba/security/CVE-2026-154253.html three times each (the fix of delta 3 appended them more than once). Keep one record per URL."
- code: F11
  category: editorial-advisory
  entry: 2026-12-20/cve-2026-125632-samba-anonymous-svcctl-memory-disclosure
  claim_id: "11aa8023b5"
  url_or_quote: "where a distribution has no fixed package yet (Debian bookworm as of 2026-12-20), restrict TCP 139 and 445 to trusted clients and set restrict anonymous = 2 if no client needs anonymous IPC$."
  summary: "Both interim measures come from the CVE-2026-125632 page and cover that flaw only; the page for CVE-2026-135113 (the DC flaw the body ranks first) says 'There is no workaround' and its LDAP, LDAPS and Global Catalog ports are not on 139/445. A DC on Debian bookworm gets no interim cover for the pre-auth LDAP overflow from this action. Say in the action that the interim steps limit CVE-2026-125632 only."
```

## Retro

The scope lists only the cited Samba pages, so the siblings the BSI list names (five uncovered CVEs) needed extra fetches to judge the F8 gap; listing the uncited ids of a cited roundup in the scope header would save those calls.
