**Model:** Sonnet 5.5 (`claude-sonnet-5-5`)
**Timestamps:** started_at=2026-12-19T05:21:01Z · ended_at=2026-12-19T05:25:07Z · duration_seconds=246

## Verification report: 2026-12-19T0355Z-intel (iter2.s4, role post-fix)

### Deltas

- 16 (Keycloak Red Hat page date): confirmed fixed. Red Hat page data carries field_cve_public_date 2026-12-15T14:30:00.000Z, and the sourcing note says the date comes from the page data.
- 17 (CVE-2026-114461 pre-auth, declined): rebuttal accepted. The release-note title reads 'Authentication Bypass to 0-click Account Takeover in Keycloak WebAuthn Passwordless Authenticator'; the entry states only that it is titled so and that the notes give no range.
- 18 (action restating Detection): confirmed fixed. actions[0] is now only the upgrade with the fixed builds, which Censys's Vulnerable Software Versions and Patch Status rows carry.
- 19 (untranslated Dutch quote): confirmed fixed. The English translation is marked 'translated from Dutch', the original is verbatim on the NCSC-NL page and the English is faithful.
- 26 (614 more DLLs): confirmed fixed. 'almost all of 614 more target other dormant WinSxS pages' matches 'Almost all of those exploits targeted other dormant WinSxS pages'.
- 27 (Cambridge City date): confirmed fixed. The page dateline is 10 December 2026 and the clause names the 2026-12-18 update (Update Friday 18 December, 9am).
- 28 (South Cambridgeshire date): confirmed fixed. The oldest block is Thursday 10 December, the label is 2026-12-10, and the 17 December update is named in the prose (Update Thursday - 17 December - Systems restored).

### F11 Editorial / less-is-more flags

#2 · 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering · claim a2eb413bf2 · "The fixed builds, the proof-of-concept dates and the statement that no exploitation is reported are Censys's reading"
  (low confidence) Red Hat's own CVE page data (access.redhat.com/security/cve/CVE-2026-127227, per-product package states) lists the fixed builds Red Hat build of Keycloak 26.4.19, 26.6.10 and Red Hat Single Sign-On 7.6.15 with state Fixed, so the fixed builds are not only Censys's reading, and the summary already attributes them to Red Hat. The sourcing note could say Red Hat's page data carries them too; advisory only.

### F14 Quantifier without source

#1 · 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net · claim d76678109d · "For hosts exposed before patching, ReversingLabs advises checking the Temporary ASP.NET Files folder for App_Web DLLs compiled since 2026-12-08"
  (low confidence) ReversingLabs gives the advice without that scope: 'Security teams should inspect their Temporary ASP.NET Files directories for suspicious App_Web assemblies compiled since December 8'. 'For hosts exposed before patching' is the entry's own narrowing and could lead a reader to skip hosts patched but not restarted (Sophos, cited in the same entry, reports exploitation where the update was installed but not restarted). Drop the scope phrase or attribute it to the entry.
  class: scope

### Verdict

CLEAN

Coverage: no missed angle found (shard s4 holds only the Keycloak entry and the NemesIIS update; whole-run checks 19 and 20 belong to s1)
Claims: 33 in scope, 33 with a verdict row (F14 1, ok 32)

### Findings summary (machine-readable)

```yaml
- code: F14
  category: quantifier-without-source
  class: scope
  entry: 2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net
  claim_id: "d76678109d"
  url_or_quote: "For hosts exposed before patching, ReversingLabs advises checking the Temporary ASP.NET Files folder for App_Web DLLs compiled since 2026-12-08"
  summary: "(low confidence) ReversingLabs gives the advice without that scope: 'Security teams should inspect their Temporary ASP.NET Files directories for suspicious App_Web assemblies compiled since December 8'. 'For hosts exposed before patching' is the entry's own narrowing and could lead a reader to skip hosts patched but not restarted (Sophos, cited in the same entry, reports exploitation where the update was installed but not restarted). Drop the scope phrase or attribute it to the entry."
- code: F11
  category: editorial-advisory
  entry: 2026-12-19/cve-2026-127227-red-hat-keycloak-external-identity-brokering
  claim_id: "a2eb413bf2"
  url_or_quote: "The fixed builds, the proof-of-concept dates and the statement that no exploitation is reported are Censys's reading"
  summary: "(low confidence) Red Hat's own CVE page data (access.redhat.com/security/cve/CVE-2026-127227, per-product package states) lists the fixed builds Red Hat build of Keycloak 26.4.19, 26.6.10 and Red Hat Single Sign-On 7.6.15 with state Fixed, so the fixed builds are not only Censys's reading, and the summary already attributes them to Red Hat. The sourcing note could say Red Hat's page data carries them too; advisory only."
```

## Retro

The Red Hat CVE page extract drops the per-product fix table (it sits in the page's embedded JSON), so the fixed-build claims needed a one-off scan of the raw html; the ledger could surface JSON-embedded table rows for access.redhat.com pages.
A 158 KB html-body grep printed an oversize result; limiting grep -o output to a window around the match avoids it.
