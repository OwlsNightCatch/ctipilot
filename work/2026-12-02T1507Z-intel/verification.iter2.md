**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-02T15:45:41Z · ended_at=2026-12-02T15:49:06Z · duration_seconds=205

## Verification report: 2026-12-02T1507Z-intel (iter2, role post-fix)

### Deltas

- F3 version pairing ("source installs"): confirmed fixed. The entry now says "VSA-2026-071 lists the appliance before 6.10.2 as affected and names appliance 6.11.0 and Xen Orchestra 6.10.2 as the releases that include the fix, with xoa-updater 0.53.0 as the fixing package"; VSA-2026-071 (fresh read) carries "Xen Orchestra Appliance before 6.10.2: Affected" and "Xen Orchestra Appliance version 6.11.0 and Xen Orchestra version 6.10.2 has been updated and includes the fix", package xoa-updater 0.53.0. VSA-2026-074 carries "Xen Orchestra before 6.10.2" and "Xen Orchestra Appliance before 6.10.2" as affected and xo-server-auth-ldap 0.10.14. No "source installs" or channel wording remains in the entry. Action, headline and summary use the same boundary.
- F3 exploitation clause: confirmed fixed. The sentence cites 071, 072 and 074 and says "None of the three advisories states exploitation". Fresh reads of all three pages (and the GitHub advisory extract) carry no "exploit", "in the wild", "actively" or CVE id. The raw GitHub page's only "exploit" hits are CVSS metric boilerplate.
- F3 /api/updater mitigation citation: confirmed fixed. "limit /api/updater to trusted networks" cites VSA-2026-071 ("only trusted networks can reach `/api/updater` endpoint"); the directory clause cites VSA-2026-074 (DenyUnauthenticatedBind on AD, remove bind_anon_dn on OpenLDAP).
- F8 GitHub advisory: confirmed fixed and accurate. GHSA-639q-f4mp-w69f: raw page shows published Dec 1, 2026 (2026-12-01T10:19:27Z), Severity High (8.1, CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H), CVE ID "No known CVE", reporter hgrgr (the same credit as VSA-2026-074), a "poc.mjs (attacker)" script, an OpenLDAP 2.5 lab with `olcAllows: bind_anon_dn`, and output `[signIn password=null] OK {... "permission":"admin" ...}`. Source date 2026-12-01 matches. The entry claims no exploitation anywhere, and the lab run is described as a lab run.
- F11 "through xoa-updater 0.53.0", affected_products, T1078: confirmed fixed. Body now reads "with xoa-updater 0.53.0 as the fixing package"; `affected_products` carries "Xen Orchestra" and "Xen Orchestra Appliance"; `techniques` is [T1190, T1078] (both active in the pin; the null-password sign-in as an existing directory user without its password is the described Valid Accounts behavior).
- F4 (low confidence) run-record VSA-2026-070 wording: confirmed fixed. The note now reads "VSA-2026-070 needs an authenticated low-privilege Xen Orchestra account"; VSA-2026-070 says an unprivileged user can retrieve the password with `xo.getAllObjects`. The other drop lines also hold: VSA-2026-075 is a missing sameSite attribute (CSRF), VSA-2026-070 and -075 are fixed by 6.11.0, the Vates feed lists the six advisories 070 to 075 dated 2026-11-30, and VSA-2026-073 (XSA-535) says a guest "can retain access to memory it no longer owns" with "no known mitigation" and no exploitation.

All 26 in-scope claims have a verdict row (26 ok). The cached Vates bodies were identical to fresh reads (VSA-2026-071 and -072 show Updated 2026-12-02 on both; the entry states no revision, so nothing to reconcile). The entry's titles, version boundaries, dates (2026-11-30 for 071/072/074, 2026-11-10 for 062, 2026-12-01 for the GitHub advisory), the "earlier authentication bypass ... was exploited" clause (VSA-2026-062: "actively exploited by a threat actor") and the derived post-patch check all hold. Classification A2 matches the A-tier Vates source and one assessor. The entry has no em dash, IOC or workflow vocabulary outside the one sourcing_note item below.

### F11. Editorial / less-is-more flags

#1 `2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater`, sourcing_note: "None of the pages read states exploitation (each was searched for exploit, in the wild and actively on 2026-12-02)". The parenthetical narrates the search method, which is composition rationale in a reader-facing field, and the note runs to three sentences. The fact holds. Trim to two sentences of provenance and drop the parenthetical. Advisory only.

### Verdict

CLEAN (truth: 0, editorial: 0, advisory: 1)

Coverage: no missed angle found. The KEV window diff lists zero additions, the 95-entry coverage brief already carries the in-window critical and high items, and two outside searches (KEV additions for 2026-12-02, Swiss municipal and cantonal incidents for 2026-12-02) surfaced nothing dated in the window.

### Findings summary (machine-readable)

```yaml
- code: F11
  category: editorial-advisory
  entry: 2026-12-02/xen-orchestra-appliance-unauthenticated-api-updater
  claim_id: 58dd3533f7
  url_or_quote: "None of the pages read states exploitation (each was searched for exploit, in the wild and actively on 2026-12-02)"
  summary: "sourcing_note narrates the pipeline's search method (each page was searched for three terms on a processing date), which is composition rationale in a reader-facing field, and runs to three sentences. The fact itself holds (no match for exploit, in the wild or actively on VSA-2026-071, -072, -074 or the GitHub advisory extract). Trim to two sentences of provenance, e.g. drop the parenthetical and keep 'None of the Vates pages or the GitHub advisory states exploitation.' Advisory only."
```

## Retro

- The scope's `fetch: fresh` on nearly every row plus five cached pages made the pass cheap: five page reads covered all 26 claims.
- The GitHub extract lacks the date and severity, so the raw HTML had to be read for them; the brief named this in advance, which saved time.
- Change: have the extract recipe surface the GitHub advisory header (published date, severity, CVE id) so no raw read is needed. Otherwise none.
